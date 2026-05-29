import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:provider/provider.dart';

import 'package:stitch_mobile/core/theme.dart';
import 'package:stitch_mobile/providers/auth_provider.dart';
import 'package:stitch_mobile/providers/fees_provider.dart';
import 'package:stitch_mobile/providers/messages_provider.dart';
import 'package:stitch_mobile/providers/announcements_provider.dart';
import 'package:stitch_mobile/providers/services_provider.dart';
import 'package:stitch_mobile/providers/properties_provider.dart';

Widget createTestApp() {
  return MultiProvider(
    providers: [
      ChangeNotifierProvider(create: (_) => AuthProvider()),
      ChangeNotifierProvider(create: (_) => FeesProvider()),
      ChangeNotifierProvider(create: (_) => MessagesProvider()),
      ChangeNotifierProvider(create: (_) => AnnouncementsProvider()),
      ChangeNotifierProvider(create: (_) => ServicesProvider()),
      ChangeNotifierProvider(create: (_) => PropertiesProvider()),
    ],
    child: MaterialApp(
      theme: AppTheme.lightTheme,
      home: const Scaffold(
        body: Center(child: Text('Stitch')),
      ),
    ),
  );
}

void main() {
  testWidgets('App renders with theme', (WidgetTester tester) async {
    await tester.pumpWidget(createTestApp());
    expect(find.text('Stitch'), findsOneWidget);
  });
}
