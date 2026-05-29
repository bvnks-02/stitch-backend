import 'package:flutter/material.dart';
import '../theme.dart';

class StatusBadge extends StatelessWidget {
  final String status;
  final double? fontSize;

  const StatusBadge({
    super.key,
    required this.status,
    this.fontSize,
  });

  Color get _color {
    switch (status.toLowerCase()) {
      case 'paid':
      case 'active':
        return AppTheme.success;
      case 'overdue':
        return AppTheme.danger;
      case 'pending':
      case 'in_progress':
        return AppTheme.warning;
      case 'closed':
      case 'cancelled':
        return AppTheme.textSecondary;
      default:
        return AppTheme.primary;
    }
  }

  IconData get _icon {
    switch (status.toLowerCase()) {
      case 'paid':
        return Icons.check_circle;
      case 'overdue':
        return Icons.error;
      case 'pending':
        return Icons.schedule;
      case 'active':
        return Icons.play_circle;
      case 'closed':
      case 'cancelled':
        return Icons.cancel;
      case 'in_progress':
        return Icons.engineering;
      default:
        return Icons.help;
    }
  }

  @override
  Widget build(BuildContext context) {
    final fs = fontSize ?? 11;
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
      decoration: BoxDecoration(
        color: _color.withValues(alpha: 0.12),
        borderRadius: BorderRadius.circular(8),
        border: Border.all(color: _color.withValues(alpha: 0.3)),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(_icon, size: fs + 2, color: _color),
          const SizedBox(width: 4),
          Text(
            status.toUpperCase(),
            style: TextStyle(
              color: _color,
              fontSize: fs,
              fontWeight: FontWeight.w700,
              letterSpacing: 0.5,
            ),
          ),
        ],
      ),
    );
  }
}
