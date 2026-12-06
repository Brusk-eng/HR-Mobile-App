"""Keep HRMS desktop icon visibility customizations outside the HRMS app."""

import frappe


def execute():
	icon_roles = {
		"Frappe HR": ["HR Manager", "HR User", "System Manager", "Script Manager"],
		"HR Setup": ["System Manager", "HR Manager", "HR User"],
	}

	for icon_name, roles in icon_roles.items():
		if not frappe.db.exists("Desktop Icon", icon_name):
			continue

		icon = frappe.get_doc("Desktop Icon", icon_name)
		icon.set("roles", [{"role": role} for role in roles])
		icon.save(ignore_permissions=True)
