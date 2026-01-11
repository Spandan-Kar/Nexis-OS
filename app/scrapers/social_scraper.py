class SocialScraper:
    COMMON_PLATFORMS = [
        "github",
        "twitter",
        "instagram",
        "reddit",
        "linkedin"
    ]

    def scan_username(self, username: str):
        findings = []

        for platform in self.COMMON_PLATFORMS:
            if len(username) > 5:
                findings.append({
                    "platform": platform,
                    "username": username,
                    "confidence": 0.6
                })

        return findings