import 'dart:convert';
import 'package:flutter/material.dart';
import '../core/api_client.dart';

class PropertyStats {
  final int totalUnits;
  final int occupiedUnits;
  final double occupancyRate;
  final double monthlyRevenue;
  final double collectionRate;

  PropertyStats({
    this.totalUnits = 0,
    this.occupiedUnits = 0,
    this.occupancyRate = 0,
    this.monthlyRevenue = 0,
    this.collectionRate = 0,
  });

  factory PropertyStats.fromJson(Map<String, dynamic> json) {
    return PropertyStats(
      totalUnits: json['total_units'] ?? 0,
      occupiedUnits: json['occupied_units'] ?? 0,
      occupancyRate: (json['occupancy_rate'] ?? 0).toDouble(),
      monthlyRevenue: (json['monthly_revenue'] ?? 0).toDouble(),
      collectionRate: (json['collection_rate'] ?? 0).toDouble(),
    );
  }
}

class PropertiesProvider with ChangeNotifier {
  final ApiClient _apiClient = ApiClient();
  PropertyStats? _stats;
  bool _isLoading = false;
  String? _errorMessage;

  PropertyStats? get stats => _stats;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  void setApiToken(String token) {
    _apiClient.setAuthToken(token);
  }

  Future<void> fetchPropertyStats(int propertyId) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiClient.get('/properties/$propertyId/stats/');
      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        _stats = PropertyStats.fromJson(data);
      } else {
        _errorMessage = 'Failed to load property stats';
      }
    } catch (e) {
      _errorMessage = 'Error loading property stats';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
}
