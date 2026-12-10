"""公開ルート /privacy が未ログインでも開けることを検証する。"""
from test_studylog import StudylogFixture


class PrivacyTest(StudylogFixture):
    def test_privacy_is_public(self):
        client = self.module.app.test_client()
        response = client.get("/privacy")
        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        self.assertIn("プライバシーポリシー", body)
        self.assertIn("運営者：Arbeit", body)
        self.assertIn("制定日：2026年12月10日", body)

    def test_other_pages_still_require_unlock(self):
        client = self.module.app.test_client()
        response = client.get("/")
        self.assertEqual(response.status_code, 303)
        self.assertEqual(response.location, "/login")


if __name__ == "__main__":
    import unittest
    unittest.main()
