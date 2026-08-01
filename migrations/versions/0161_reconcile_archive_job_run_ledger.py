"""Preserve the retired archive-ledger revision for production compatibility.

Revision ID: 0161_reconcile_archive_job_run_ledger
Revises: 0160_ai_audience_wecom_contacts_view_repair
"""

from __future__ import annotations


revision = "0161_reconcile_archive_job_run_ledger"
down_revision = "0160_ai_audience_wecom_contacts_view_repair"
branch_labels = None
depends_on = None


def upgrade() -> None:
    """Keep the historical revision addressable without restoring retired logic."""


def downgrade() -> None:
    """The compatibility marker has no schema changes to reverse."""
