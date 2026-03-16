from flask import Blueprint, request, jsonify, render_template
from app.services import database_sqlite as database_service
from app.services import mail_service
from app.routes.auth_routes import login_required, admin_required
from datetime import datetime
from flask_mail import Message
from app.config import Config
from app.services.mail_service import mail

bp = Blueprint('mail', __name__, url_prefix='/mail')

@bp.route('/send', methods=['POST'])
@login_required
@admin_required
def send_mail():
    try:
        data = request.get_json()
        recipient = data.get('recipient')

        # Just pretend we sent
        print(f"📧 Would have sent to: {recipient}")

        return jsonify({'success': True, 'message': 'Email would have been sent!'})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@bp.route('/send-bulk-report', methods=['POST'])
@login_required
@admin_required
def send_bulk_report():
    """Send filtered records to multiple recipients (TEMP VERSION - SKIPS ACTUAL EMAIL)"""
    try:
        data = request.get_json()
        recipients = data.get('recipients', [])

        if not recipients:
            return jsonify({'success': False, 'error': 'No recipients specified'}), 400

        # Just pretend we sent emails
        print(f"📧 Would have sent to: {recipients}")

        return jsonify({
            'success': True,
            'message': f'Would have sent to {len(recipients)} recipients',
            'sent_count': len(recipients),
            'fail_count': 0
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@bp.route('/preview/<employee_id>')
@login_required
def preview_mail(employee_id):
    """Preview email content for debugging"""
    employee = database_service.get_employee_by_id(employee_id)
    proceedings = database_service.get_proceedings_by_employee(employee_id)

    return render_template('components/proceedings_table.html',
                         proceedings=proceedings if proceedings else [],
                         employee=employee if employee else {},
                         now=datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

@bp.route('/test', methods=['GET'])
def test_route():
    return jsonify({'message': 'Mail routes are working!'})