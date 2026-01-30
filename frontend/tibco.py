"""Tibco integration helpers (stub).

This module provides a placeholder function to send messages to a Tibco
integration endpoint. In production replace with the real Tibco client
or HTTP details and proper authentication.
"""
import os
import json
import logging
try:
    # use requests if available
    import requests
except Exception:
    requests = None

logger = logging.getLogger(__name__)


def send_payment_to_tibco(payment):
    """Send a payment payload to Tibco (simulated).

    Reads `TIBCO_ENDPOINT` from env. If not set, logs and returns a simulated response.
    """
    endpoint = os.environ.get('TIBCO_ENDPOINT')
    payload = {
        'payment_id': payment.id,
        'phone': payment.phone,
        'amount': str(payment.amount),
        'status': payment.status,
        'created_at': payment.created_at.isoformat(),
    }

    if not endpoint:
        logger.info('Tibco endpoint not set; skipping real send. Payload: %s', payload)
        return {'status': 'skipped', 'payload': payload}

    if requests is None:
        logger.warning('requests not installed; cannot send to Tibco. Endpoint: %s', endpoint)
        return {'status': 'error', 'reason': 'requests_missing'}

    try:
        resp = requests.post(endpoint, json=payload, timeout=10)
        resp.raise_for_status()
        return {'status': 'ok', 'response_code': resp.status_code, 'body': resp.text}
    except Exception as exc:
        logger.exception('Failed to send to Tibco')
        return {'status': 'error', 'reason': str(exc)}
