import 'package:flutter/material.dart';
import '../theme.dart';

class StitchAppBar extends StatelessWidget implements PreferredSizeWidget {
  final String title;
  final List<Widget>? actions;
  final Widget? leading;
  final bool centerTitle;

  const StitchAppBar({
    super.key,
    required this.title,
    this.actions,
    this.leading,
    this.centerTitle = true,
  });

  @override
  Widget build(BuildContext context) {
    return ClipRRect(
      child: Container(
        decoration: BoxDecoration(
          color: AppTheme.glassBg,
          border: Border(
            bottom: BorderSide(color: AppTheme.divider.withValues(alpha: 0.5)),
          ),
        ),
        child: AppBar(
          leading: leading,
          title: Text(
            title,
            style: const TextStyle(
              color: AppTheme.textPrimary,
              fontSize: 18,
              fontWeight: FontWeight.w600,
            ),
          ),
          centerTitle: centerTitle,
          actions: actions,
          backgroundColor: Colors.transparent,
          elevation: 0,
          scrolledUnderElevation: 1,
        ),
      ),
    );
  }

  @override
  Size get preferredSize => const Size.fromHeight(kToolbarHeight);
}
