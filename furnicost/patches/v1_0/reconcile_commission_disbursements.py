import frappe
from frappe.utils import flt
from furnicost.furnicost.doctype.project_commission.project_commission import _reconcile_disbursements


def execute():
	# Old creation code added each tracked allocation to paid immediately.
	# Seed that historical contribution once, then remove only non-submitted sums.
	for name in frappe.get_all("Project Commission", pluck="name"):
		frappe.db.sql("select name from `tabProject Commission` where name = %s for update", name)
		source = frappe.get_doc("Project Commission", name)
		if not source.get("disbursements"):
			continue
		for row in source.disbursements:
			if row.reference_doctype in ("Employee Incentive", "Petty Expense") and row.reference_document:
				row.accounted_amount = flt(row.amount)
		_reconcile_disbursements(source)
