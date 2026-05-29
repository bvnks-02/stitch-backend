import 'dart:convert';
import 'package:flutter/material.dart';
import '../core/api_client.dart';
import '../models/announcement.dart';

class AnnouncementsProvider with ChangeNotifier {
  final ApiClient _apiClient = ApiClient();
  List<Announcement> _announcements = [];
  bool _isLoading = false;
  String? _errorMessage;

  List<Announcement> get announcements => _announcements;
  List<Announcement> get pinned =>
      _announcements.where((a) => a.isPinned).toList();
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  void setApiToken(String token) {
    _apiClient.setAuthToken(token);
  }

  Future<void> fetchAnnouncements() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiClient.get('/announcements/');
      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        _announcements =
            data.map((json) => Announcement.fromJson(json)).toList();
      } else {
        _errorMessage = 'Failed to load announcements';
      }
    } catch (e) {
      _errorMessage = 'Error loading announcements';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> reactToAnnouncement(int announcementId, String reaction) async {
    try {
      await _apiClient.post(
        '/announcements/$announcementId/react/',
        body: {'reaction': reaction},
      );
      await fetchAnnouncements();
    } catch (_) {}
  }
}
