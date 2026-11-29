class ExpenseApprovalError(Exception):
    pass


class Expense:
    def __init__(self, expense_id, creator_id, status):
        self.expense_id = expense_id
        self.creator_id = creator_id
        self.status = status


def approve_expense(expense, approver_id, role):

    allowed_roles = ["admin", "approver"]

    # Check authorization.
    if role not in allowed_roles:
        raise ExpenseApprovalError(
            "User is not authorized to approve expenses"
        )

    # Prevent self-approval.
    if expense.creator_id == approver_id:
        raise ExpenseApprovalError(
            "Expense creators cannot approve their own expenses"
        )

    # Check expense status.
    if expense.status != "submitted":
        raise ExpenseApprovalError(
            "Expense is not awaiting approval"
        )

    expense.status = "approved"

    return "Expense approved successfully"


# Example usage.

expense = Expense(
    expense_id="EXP001",
    creator_id="USER001",
    status="submitted"
)

try:
    result = approve_expense(
        expense,
        approver_id="USER001",
        role="approver"
    )

    print(result)

except ExpenseApprovalError as error:
    print("Approval rejected:", error)
