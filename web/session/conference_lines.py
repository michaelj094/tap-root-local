from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime, timedelta
from django.utils import timezone


@dataclass
class ConferenceLine:
    id: int
    url: str
    pin: Optional[str] = None
    number: Optional[str] = None
    country_code: str = "US"


class ConferenceLineRegistry:
    US = "US"
    EU = "EU"
    IN = "IN"
    GB = "GB"
    CA = "CA"

    _lines = [
        ConferenceLine(
            id=1,
            url="https://www.uberconference.com/taprootmarketplace",
            pin="54267",
            number="7162939404",
        ),
        ConferenceLine(
            id=2,
            url="https://www.uberconference.com/taprootmarketplace2",
            pin="71746",
            number="7247073458",
        ),
        ConferenceLine(
            id=3,
            url="https://www.uberconference.com/taprootmarketplace3",
            pin="43105",
            number="8572163362",
        ),
        ConferenceLine(
            id=4,
            url="https://www.uberconference.com/taprootmarketplace4",
            pin="00926",
            number="8572164718",
        ),
        ConferenceLine(
            id=5,
            url="https://www.uberconference.com/taprootmarketplace5",
            pin="27806",
            number="4012834783",
        ),
        ConferenceLine(
            id=6,
            url="https://www.uberconference.com/taprootplus6",
            pin="06005",
            number="9282601228",
        ),
        ConferenceLine(
            id=7,
            url="https://www.uberconference.com/taprootplus7",
            pin="14446",
            number="9282601231",
        ),
        ConferenceLine(
            id=8,
            url="https://www.uberconference.com/taprootplus8",
            pin="05335",
            number="9282601234",
        ),
        ConferenceLine(
            id=9,
            url="https://www.uberconference.com/taprootplus9",
            pin="40214",
            number="8572164099",
        ),
        ConferenceLine(
            id=10,
            url="https://www.uberconference.com/taprootplus10",
            pin="69932",
            number="8572164102",
        ),
        ConferenceLine(
            id=11,
            url="https://www.uberconference.com/taprootplus11",
            pin="17892",
            number="8572164106",
        ),
        ConferenceLine(
            id=12,
            url="https://www.uberconference.com/taprootplus12",
            pin="34533",
            number="8572164109",
        ),
        ConferenceLine(
            id=13,
            url="https://www.uberconference.com/taprootplus13",
            pin="86034",
            number="6236003528",
        ),
        ConferenceLine(
            id=14,
            url="https://www.uberconference.com/taprootplus14",
            pin="87991",
            number="7162937925",
        ),
        ConferenceLine(
            id=15,
            url="https://www.uberconference.com/taprootplus15",
            pin="58148",
            number="7162937930",
        ),
        ConferenceLine(
            id=16, url="https://www.uberconference.com/taprootplus16", country_code=CA
        ),
        ConferenceLine(
            id=17, url="https://www.uberconference.com/taprootplus17", country_code=CA
        ),
        ConferenceLine(
            id=20, url="https://www.uberconference.com/taprootplusuk01", country_code=GB
        ),
        ConferenceLine(
            id=21, url="https://www.uberconference.com/taprootplusuk02", country_code=GB
        ),
        ConferenceLine(
            id=22, url="https://www.uberconference.com/taprootplusuk03", country_code=GB
        ),
        ConferenceLine(
            id=23, url="https://www.uberconference.com/taprootplusuk04", country_code=EU
        ),
        ConferenceLine(
            id=24, url="https://www.uberconference.com/taprootplusuk05", country_code=EU
        ),
        ConferenceLine(
            id=30,
            url="https://www.uberconference.com/taprootplusindia01",
            country_code=EU,
        ),
        ConferenceLine(
            id=31,
            url="https://www.uberconference.com/taprootplusindia02",
            country_code=EU,
        ),
        ConferenceLine(
            id=32,
            url="https://www.uberconference.com/taprootplusindia03",
            country_code=IN,
        ),
        ConferenceLine(
            id=33,
            url="https://www.uberconference.com/taprootplusindia04",
            country_code=IN,
        ),
        ConferenceLine(
            id=34,
            url="https://www.uberconference.com/taprootplusindia05",
            country_code=IN,
        ),
    ]

    @classmethod
    def all(cls) -> List[ConferenceLine]:
        return cls._lines

    @classmethod
    def find(cls, id: int) -> Optional[ConferenceLine]:
        return next((line for line in cls._lines if line.id == id), None)

    @classmethod
    def where(cls, **kwargs) -> List[ConferenceLine]:
        result = cls._lines
        for key, value in kwargs.items():
            result = [line for line in result if getattr(line, key) == value]
        return result

    @classmethod
    def open_line(cls, country_code: str, datetime_obj: datetime) -> Optional[ConferenceLine]:
        from session.models import SessionInquiry
        from project.models import ProjectInquiry

        start_at = datetime_obj - timedelta(minutes=90)
        end_at = datetime_obj + timedelta(minutes=90)

        # Get conference lines in use
        project_lines = ProjectInquiry.objects.filter(
            state="confirmed", scheduled_for__range=(start_at, end_at)
        ).values_list("conference_line_id", flat=True)

        session_lines = SessionInquiry.objects.filter(
            state="matched", scheduled_for__range=(start_at, end_at)
        ).values_list("conference_line_id", flat=True)

        in_use_ids = set(list(project_lines) + list(session_lines))
        available_lines = [
            line
            for line in cls.where(country_code=country_code)
            if line.id not in in_use_ids
        ]

        return available_lines[0] if available_lines else None

    @classmethod
    def open_line_exists(cls, country, datetime_obj: datetime) -> bool:
        return cls.open_line(country, datetime_obj) is not None
