
import sqlite3
from pathlib import Path


# Store the database in the main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATABASE_PATH = PROJECT_ROOT / "finpilot.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():

    with get_connection() as connection:

        # Financial profile
        connection.execute("""
            CREATE TABLE IF NOT EXISTS financial_profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                monthly_income REAL NOT NULL,
                monthly_expenses REAL NOT NULL,
                essential_expenses REAL NOT NULL,
                existing_savings REAL NOT NULL,
                has_emergency_fund INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Emergency fund plans
        connection.execute("""
            CREATE TABLE IF NOT EXISTS emergency_fund_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id INTEGER NOT NULL,
                target_amount REAL NOT NULL,
                allocated_savings REAL NOT NULL,
                remaining_amount REAL NOT NULL,
                bank_percentage REAL NOT NULL,
                bank_amount REAL NOT NULL,
                liquid_fund_percentage REAL NOT NULL,
                liquid_fund_amount REAL NOT NULL,
                monthly_contribution REAL NOT NULL,
                months_required INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (profile_id)
                    REFERENCES financial_profiles(id)
            )
        """)

        # Risk assessments
        connection.execute("""
            CREATE TABLE IF NOT EXISTS risk_assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id INTEGER NOT NULL,
                risk_preference TEXT NOT NULL,
                allocation TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (profile_id)
                    REFERENCES financial_profiles(id)
            )
        """)

        # Portfolio plans
        connection.execute("""
            CREATE TABLE IF NOT EXISTS portfolio_plans (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                profile_id INTEGER NOT NULL,
                investment_budget REAL NOT NULL,
                allocation TEXT NOT NULL,
                category_amounts TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (profile_id)
                    REFERENCES financial_profiles(id)
            )
        """)

        # Simulated investments
        connection.execute("""
            CREATE TABLE IF NOT EXISTS simulated_transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id TEXT UNIQUE NOT NULL,
                scheme_name TEXT NOT NULL,
                investment_amount REAL NOT NULL,
                investment_type TEXT NOT NULL,
                transaction_date TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)

        # SIP records
        connection.execute("""
            CREATE TABLE IF NOT EXISTS sip_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                scheme_name TEXT NOT NULL,
                monthly_amount REAL NOT NULL,
                duration_months INTEGER NOT NULL,
                expected_annual_return REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

    print("FinPilot database initialized successfully.")


def save_financial_profile(profile):

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO financial_profiles (
                monthly_income,
                monthly_expenses,
                essential_expenses,
                existing_savings,
                has_emergency_fund
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            profile["monthly_income"],
            profile["monthly_expenses"],
            profile["essential_monthly_expenses"],
            profile["existing_savings"],
            int(profile["has_emergency_fund"])
        ))

        return cursor.lastrowid


def get_financial_profiles():

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT * FROM financial_profiles
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]

def save_emergency_fund_plan(profile_id, plan):

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO emergency_fund_plans (
                profile_id,
                target_amount,
                allocated_savings,
                remaining_amount,
                bank_percentage,
                bank_amount,
                liquid_fund_percentage,
                liquid_fund_amount,
                monthly_contribution,
                months_required
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            profile_id,
            plan["target_amount"],
            plan["allocated_existing_savings"],
            plan["remaining_amount"],
            plan["bank_percentage"],
            plan["bank_amount"],
            plan["liquid_fund_percentage"],
            plan["liquid_fund_amount"],
            plan["monthly_contribution"],
            plan["months_required"]
        ))

        return cursor.lastrowid


def get_emergency_fund_plans(profile_id):

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT *
            FROM emergency_fund_plans
            WHERE profile_id = ?
            ORDER BY id DESC
        """, (profile_id,)).fetchall()

        return [dict(row) for row in rows]

import json


def save_risk_assessment(profile_id, risk_result):

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO risk_assessments (
                profile_id,
                risk_preference,
                allocation
            )
            VALUES (?, ?, ?)
        """, (
            profile_id,
            risk_result["risk_preference"],
            json.dumps(risk_result["allocation"])
        ))

        return cursor.lastrowid


def save_portfolio_plan(profile_id, portfolio_plan):

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO portfolio_plans (
                profile_id,
                investment_budget,
                allocation,
                category_amounts
            )
            VALUES (?, ?, ?, ?)
        """, (
            profile_id,
            portfolio_plan["monthly_investment_budget"],
            json.dumps(portfolio_plan["allocation"]),
            json.dumps(portfolio_plan["monthly_category_amounts"])
        ))

        return cursor.lastrowid


def save_simulated_transaction(transaction):

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO simulated_transactions (
                transaction_id,
                scheme_name,
                investment_amount,
                investment_type,
                transaction_date,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            transaction["transaction_id"],
            transaction["scheme_name"],
            transaction["investment_amount"],
            transaction["investment_type"],
            transaction["transaction_date"],
            transaction["status"]
        ))

        return cursor.lastrowid


def save_sip_record(sip):

    with get_connection() as connection:

        cursor = connection.execute("""
            INSERT INTO sip_records (
                scheme_name,
                monthly_amount,
                duration_months,
                expected_annual_return
            )
            VALUES (?, ?, ?, ?)
        """, (
            sip["scheme_name"],
            sip["monthly_amount"],
            sip["duration_months"],
            sip["expected_annual_return"]
        ))

        return cursor.lastrowid

def get_simulated_transactions():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM simulated_transactions
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def get_sip_records():
    with get_connection() as connection:
        rows = connection.execute("""
            SELECT *
            FROM sip_records
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]
