import re
from datetime import datetime

class UserValidation:
    @staticmethod
    def validate_email(email: str) -> bool:
        if not email or not isinstance(email, str):
            return False
        # No spaces allowed
        if ' ' in email:
            return False

        pattern = re.compile(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')
        return bool(pattern.match(email))

    @staticmethod
    def validate_username(username: str) -> bool:
        if not username or not isinstance(username, str):
            return False
        pattern = re.compile(r'^[A-Za-z0-9_]{3,20}$')
        return bool(pattern.match(username))

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if not phone or not isinstance(phone, str):
            return False
        if not phone.isdigit():
            return False
        if len(phone) == 11 and phone.startswith(('010', '011', '012', '015')):
            return True
        if len(phone) == 12 and phone.startswith(('2010', '2011', '2012', '2015')):
            return True
        return False

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        if not national_id or not isinstance(national_id, str):
            return False
        if not national_id.isdigit():
            return False
        if len(national_id) != 14:
            return False


        century = national_id[0]
        if century not in ('2', '3'):
            return False

        year_part = national_id[1:3]
        month_part = national_id[3:5]
        day_part = national_id[5:7]
        gov_code_part = national_id[7:9]

        try:
            month = int(month_part)
            day = int(day_part)
            gov = int(gov_code_part)
        except ValueError:
            return False

        if not (1 <= month <= 12):
            return False
        if not (1 <= day <= 31):
            return False

        full_year = (1900 if century == '2' else 2000) + int(year_part)
        try:
            datetime(full_year, month, day)
        except ValueError:
            return False

        if not (1 <= gov <= 88):
            return False

        return True