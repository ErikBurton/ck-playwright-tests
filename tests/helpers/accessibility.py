class AccessibilityChecker:
    def __init__(self, page):
        self.page = page

    def run(self):
        # 1. Inject axe-core from CDN
        self.page.add_script_tag(
            url=(
                "https://cdnjs.cloudflare.com/ajax/libs/"
                "axe-core/4.8.4/axe.min.js"
            )
        )

        # 2. Run axe inside the browser
        results = self.page.evaluate("""
            async () => {
                return await axe.run();
            }
        """)

        return results

    def violations(self):
        results = self.run()
        return results["violations"]
