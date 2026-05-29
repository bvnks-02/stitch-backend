import 'dart:convert';
import 'package:flutter/material.dart';
import '../core/api_client.dart';
import '../models/service_request.dart';

class ServicesProvider with ChangeNotifier {
  final ApiClient _apiClient = ApiClient();
  List<ServiceRequest> _requests = [];
  List<ServiceProvider> _providers = [];
  bool _isLoading = false;
  String? _errorMessage;

  List<ServiceRequest> get requests => _requests;
  List<ServiceProvider> get providers => _providers;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  void setApiToken(String token) {
    _apiClient.setAuthToken(token);
  }

  Future<void> fetchServiceRequests() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiClient.get('/service-requests/');
      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        _requests = data.map((json) => ServiceRequest.fromJson(json)).toList();
      } else {
        _errorMessage = 'Failed to load service requests';
      }
    } catch (e) {
      _errorMessage = 'Error loading service requests';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> fetchProviders() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiClient.get('/service-providers/');
      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        _providers =
            data.map((json) => ServiceProvider.fromJson(json)).toList();
      } else {
        _errorMessage = 'Failed to load providers';
      }
    } catch (e) {
      _errorMessage = 'Error loading providers';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<bool> createServiceRequest({
    required String category,
    required String description,
  }) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiClient.post(
        '/service-requests/',
        body: {'category': category, 'description': description},
      );
      if (response.statusCode == 201) {
        await fetchServiceRequests();
        return true;
      } else {
        _errorMessage = 'Failed to create request';
      }
    } catch (e) {
      _errorMessage = 'Error creating request';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
    return false;
  }
}
