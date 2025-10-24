import unittest
from user_validation import UserValidation

class TestUserValidationEmail(unittest.TestCase):
    def test_valid_email_returns_true(self):
        email = "user@example.com"

        result = UserValidation.validate_email(email)

        self.assertTrue(result)

    def test_missing_at_symbol_returns_false(self):
        email = "userexample.com"
        result = UserValidation.validate_email(email)
        self.assertFalse(result)

    def test_missing_domain_returns_false(self):
        email = "user@"
        result = UserValidation.validate_email(email)
        self.assertFalse(result)

    def test_invalid_tld_returns_false(self):
        email = "user@mail.c"
        result = UserValidation.validate_email(email)
        self.assertFalse(result)

    def test_email_with_subdomain_returns_true(self):
        email = "user@mail.company.com"
        result = UserValidation.validate_email(email)
        self.assertTrue(result)

    def test_email_with_special_characters_returns_true(self):
        email = "ramy.gomaa_21@mail.co"
        result = UserValidation.validate_email(email)
        self.assertTrue(result)

    def test_uppercase_email_returns_true(self):
        email = "USER@MAIL.COM"
        result = UserValidation.validate_email(email)
        self.assertTrue(result)

    def test_email_with_space_returns_false(self):
        email = "user name@mail.com"
        result = UserValidation.validate_email(email)
        self.assertFalse(result)

    def test_empty_email_returns_false(self):
        email = ""
        result = UserValidation.validate_email(email)
        self.assertFalse(result)

    def test_null_email_returns_false(self):
        email = None
        result = UserValidation.validate_email(email)
        self.assertFalse(result)

class TestUserValidationUsername(unittest.TestCase):

    def test_valid_username_returns_true(self):
        username = "ramy_gomaa"
        result = UserValidation.validate_username(username)
        self.assertTrue(result)

    def test_username_too_short_returns_false(self):
        username = "ab"
        result = UserValidation.validate_username(username)
        self.assertFalse(result)

    def test_username_too_long_returns_false(self):
        username = "ramygomaaisaverylongusername"
        result = UserValidation.validate_username(username)
        self.assertFalse(result)

    def test_username_with_spaces_returns_false(self):
        username = "ramy gomaa"
        result = UserValidation.validate_username(username)
        self.assertFalse(result)

    def test_username_with_symbols_returns_false(self):
        username = "ramy@123"
        result = UserValidation.validate_username(username)
        self.assertFalse(result)

    def test_username_with_digits_returns_true(self):
        username = "ramy123"
        result = UserValidation.validate_username(username)
        self.assertTrue(result)

    def test_empty_username_returns_false(self):
        username = ""
        result = UserValidation.validate_username(username)
        self.assertFalse(result)

    def test_null_username_returns_false(self):
        username = None
        result = UserValidation.validate_username(username)
        self.assertFalse(result)

class TestUserValidationPhoneNumber(unittest.TestCase):

    def test_valid_vodafone_number_returns_true(self):
        phone = "01012345678"
        result = UserValidation.validate_phone_number(phone)
        self.assertTrue(result)

    def test_valid_orange_number_returns_true(self):
        phone = "01234567890"
        result = UserValidation.validate_phone_number(phone)
        self.assertTrue(result)

    def test_valid_etisalat_number_returns_true(self):
        phone = "01198765432"
        result = UserValidation.validate_phone_number(phone)
        self.assertTrue(result)

    def test_valid_we_number_returns_true(self):
        phone = "01555555555"
        result = UserValidation.validate_phone_number(phone)
        self.assertTrue(result)

    def test_valid_vodafone_with_country_code_returns_true(self):
        phone = "201012345678"
        result = UserValidation.validate_phone_number(phone)
        self.assertTrue(result)

    def test_valid_orange_with_country_code_returns_true(self):
        phone = "201234567890"
        result = UserValidation.validate_phone_number(phone)
        self.assertTrue(result)

    def test_invalid_prefix_returns_false(self):
        phone = "01812345678"
        result = UserValidation.validate_phone_number(phone)
        self.assertFalse(result)

    def test_too_short_returns_false(self):
        phone = "0101234567"
        result = UserValidation.validate_phone_number(phone)
        self.assertFalse(result)

    def test_too_long_returns_false(self):
        phone = "010123456789"
        result = UserValidation.validate_phone_number(phone)
        self.assertFalse(result)

    def test_contains_characters_returns_false(self):
        phone = "01012abc678"
        result = UserValidation.validate_phone_number(phone)
        self.assertFalse(result)

    def test_empty_phone_returns_false(self):
        phone = ""
        result = UserValidation.validate_phone_number(phone)
        self.assertFalse(result)

    def test_null_phone_returns_false(self):
        phone = None
        result = UserValidation.validate_phone_number(phone)
        self.assertFalse(result)

class TestUserValidationNationalID(unittest.TestCase):

    def test_valid_national_id_returns_true(self):
        nid = "29812251234567"
        result = UserValidation.validate_national_id(nid)
        self.assertTrue(result)

    def test_national_id_too_short_returns_false(self):
        nid = "2981225123456"
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

    def test_national_id_too_long_returns_false(self):
        nid = "298122512345678"
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

    def test_national_id_contains_letters_returns_false(self):
        nid = "2981225AB34567"
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

    def test_invalid_century_code_returns_false(self):
        nid = "19812251234567"
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

    def test_invalid_month_returns_false(self):
        nid = "29813251234567"
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

    def test_invalid_day_returns_false(self):
        nid = "29812323234567"
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

    def test_invalid_governorate_code_returns_false(self):
        nid = "29812380034567"
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

    def test_empty_national_id_returns_false(self):
        nid = ""
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

    def test_null_national_id_returns_false(self):
        nid = None
        result = UserValidation.validate_national_id(nid)
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()