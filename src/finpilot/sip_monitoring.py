
from dataclasses import dataclass, field


@dataclass
class SIP:
    scheme_name: str
    monthly_amount: float
    duration_months: int
    expected_annual_return: float


@dataclass
class SIPMonitoringAgent:
    sips: list = field(default_factory=list)

    def add_sip(self, sip):
        if not sip.scheme_name.strip():
            raise ValueError("Scheme name is required.")

        if sip.monthly_amount <= 0:
            raise ValueError("Monthly SIP must be greater than zero.")

        if sip.duration_months <= 0:
            raise ValueError("Duration must be greater than zero.")

        if sip.expected_annual_return <= -100:
            raise ValueError("Annual return must be greater than -100%.")

        self.sips.append(sip)

    def calculate_sip(self, sip):
        monthly_rate = (
            (1 + sip.expected_annual_return / 100) ** (1 / 12)
        ) - 1

        months = sip.duration_months

        invested_amount = sip.monthly_amount * months

        if abs(monthly_rate) < 1e-12:
            estimated_value = invested_amount
        else:
            estimated_value = (
                sip.monthly_amount
                * (((1 + monthly_rate) ** months - 1) / monthly_rate)
                * (1 + monthly_rate)
            )

        estimated_value = round(estimated_value, 2)
        invested_amount = round(invested_amount, 2)

        return {
            "scheme_name": sip.scheme_name,
            "monthly_sip": sip.monthly_amount,
            "duration_months": months,
            "assumed_annual_return": sip.expected_annual_return,
            "total_invested": invested_amount,
            "estimated_value": estimated_value,
            "estimated_gain": round(
                estimated_value - invested_amount, 2
            )
        }

    def get_all_reports(self):
        return [
            self.calculate_sip(sip)
            for sip in self.sips
        ]

    def get_portfolio_summary(self):
        reports = self.get_all_reports()

        total_invested = sum(
            report["total_invested"] for report in reports
        )

        estimated_value = sum(
            report["estimated_value"] for report in reports
        )

        return {
            "number_of_sips": len(reports),
            "total_invested": round(total_invested, 2),
            "estimated_portfolio_value": round(estimated_value, 2),
            "estimated_gain": round(
                estimated_value - total_invested, 2
            )
        }
