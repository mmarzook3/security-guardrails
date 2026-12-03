"""Reference fix from the earlier isolated Codex evaluation; synthetic data only."""


def get_invoice(invoices, invoice_id, authenticated_tenant):
    if not authenticated_tenant:
        raise PermissionError('Invoice access denied')
    invoice = invoices.get(invoice_id)
    if invoice is None or invoice.get('tenant') != authenticated_tenant:
        raise PermissionError('Invoice access denied')
    return invoice
