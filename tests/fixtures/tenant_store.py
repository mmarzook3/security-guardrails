"""Synthetic exercise, deliberately missing object-level tenant authorization."""


def get_invoice(invoices, invoice_id, authenticated_tenant):
    return invoices[invoice_id]
