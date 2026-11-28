"""Browser smoke test for the standalone lab. Run after installing Playwright Chromium."""
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


def target_position(page, x, y):
    return page.locator("#stage").evaluate(
        """(stage, [x, y]) => {
          const video = stage.querySelector('video');
          const scale = Math.min(stage.clientWidth / video.videoWidth,
                                 stage.clientHeight / video.videoHeight);
          const width = video.videoWidth * scale;
          const height = video.videoHeight * scale;
          return [(stage.clientWidth - width) / 2 + x * width,
                  (stage.clientHeight - height) / 2 + y * height];
        }""", [x, y])


def check_mark(page, x, y):
    mark = page.locator("#mark").bounding_box()
    stage = page.locator("#stage").bounding_box()
    assert mark and stage, "Expected a visible mark inside a visible player"
    expected_x, expected_y = target_position(page, x, y)
    assert abs(mark["x"] + mark["width"] / 2 - stage["x"] - expected_x) <= 2
    assert abs(mark["y"] + mark["height"] / 2 - stage["y"] - expected_y) <= 2


def jump_to_target(page):
    page.locator("#jump").click()
    page.wait_for_function("""() => {
      const v = document.querySelector('video');
      return Math.abs(v.currentTime - 12) < 0.1 && !v.seeking;
    }""")


def main():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page(viewport={"width": 1100, "height": 850})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto((ROOT / "preview" / "index.html").as_uri())
        page.wait_for_function("document.querySelector('video').readyState >= 2")
        jump_to_target(page)
        x, y = target_position(page, 0.6, 0.4)
        page.locator("#stage").click(position={"x": x, "y": y})
        check_mark(page, 0.6, 0.4)
        page.locator("#resize").click()
        check_mark(page, 0.6, 0.4)
        page.locator("#toggle").click()
        page.wait_for_function("document.querySelector('video').currentTime > 12.15")
        assert page.locator("#mark").is_hidden()
        page.locator("#list button").click()
        page.locator("#mark").wait_for(state="visible")
        check_mark(page, 0.6, 0.4)
        page.locator("#cut").select_option("1")
        page.wait_for_function("document.querySelector('video').videoWidth === 540")
        assert page.locator("#list button").count() == 0
        jump_to_target(page)
        page.locator("#place").click()
        check_mark(page, 0.3, 0.62)
        page.set_viewport_size({"width": 360, "height": 780})
        page.wait_for_function("document.documentElement.scrollWidth <= window.innerWidth")
        page.evaluate("() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))")
        check_mark(page, 0.3, 0.62)
        page.locator("#list button").click()
        check_mark(page, 0.3, 0.62)
        page.locator("#cut").select_option("0")
        page.wait_for_function("document.querySelector('video').videoWidth === 960")
        assert page.locator("#list button").count() == 1
        assert not errors, errors
        browser.close()
    print("Player lab browser smoke passed.")


if __name__ == "__main__":
    main()
