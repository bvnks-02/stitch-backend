import 'dart:convert';
import 'package:flutter/material.dart';
import '../core/api_client.dart';
import '../models/user.dart';

class AuthProvider with ChangeNotifier {
  final ApiClient _apiClient = ApiClient();
  String? _token;
  bool _isLoading = false;
  User? _currentUser;
  String? _error;

  bool get isAuthenticated => _token != null;
  bool get isLoading => _isLoading;
  User? get currentUser => _currentUser;
  String? get error => _error;
  ApiClient get apiClient => _apiClient;

  Future<void> login(String email, String password) async {
    _isLoading = true;
    _error = null;
    notifyListeners();

    try {
      final response = await _apiClient.post(
        '/auth/login/',
        body: {'email': email, 'password': password},
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        _token = data['token'] ?? data['access'];
        _apiClient.setAuthToken(_token);
        try {
          await _fetchCurrentUser();
        } catch (_) {
          _apiClient.setAuthToken(null);
          _token = null;
          _error = 'Failed to load user profile. Please try again.';
          return;
        }
      } else {
        final data = jsonDecode(response.body);
        _error = data['detail'] ?? 'Invalid email or password';
      }
    } catch (e) {
      _error = 'Connection error. Please try again.';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> _fetchCurrentUser() async {
    final response = await _apiClient.get('/users/me/');
    if (response.statusCode == 200) {
      final data = jsonDecode(response.body);
      _currentUser = User.fromJson(data);
    } else {
      throw Exception('Failed to fetch user: ${response.statusCode}');
    }
  }

  Future<void> loadUser() async {
    if (_token != null && _currentUser == null) {
      _apiClient.setAuthToken(_token);
      await _fetchCurrentUser();
      notifyListeners();
    }
  }

  void logout() {
    _token = null;
    _currentUser = null;
    _apiClient.setAuthToken(null);
    notifyListeners();
  }
}
