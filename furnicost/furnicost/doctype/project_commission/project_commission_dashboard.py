from frappe import _


def get_data():
	return {
		# Frappe's form dashboard requires a fieldname to fetch link counts.
		"fieldname": "name",
		"internal_links": {
			"Employee Incentive": ["commission_employee_incentives", "name"],
			"Petty Expense": ["commission_petty_expenses", "name"],
		},
		"transactions": [{
			"label": _("Commission Disbursements"),
			"items": ["Employee Incentive", "Petty Expense"],
		}],
	}
