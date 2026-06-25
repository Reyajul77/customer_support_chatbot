import unittest

import chatbot.gemini_service as gemini_service
import chatbot.knowledge_base as knowledge_base


class BrandingTests(unittest.TestCase):
    def test_refresh_system_instruction_uses_latest_company_name(self):
        service = object.__new__(gemini_service.GeminiService)
        knowledge_base.COMPANY_NAME = "LG Store"

        service.refresh_system_instruction()

        self.assertIn("LG Store", service.system_instruction)
        self.assertEqual(service.company_name, "LG Store")


if __name__ == "__main__":
    unittest.main()
