import 'dart:convert';
import 'package:flutter/material.dart';
import '../core/api_client.dart';
import '../models/fee.dart';

class FeesProvider with ChangeNotifier {
  final ApiClient _apiClient = ApiClient();
  List<Fee> _fees = [];
  List<HabitantPayment> _myPayments = [];
  PaymentSummary? _summary;
  bool _isLoading = false;
  String? _errorMessage;

  List<Fee> get fees => _fees;
  List<HabitantPayment> get myPayments => _myPayments;
  PaymentSummary? get summary => _summary;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  void setApiToken(String token) {
    _apiClient.setAuthToken(token);
  }

  Future<void> fetchFees() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiClient.get('/fees/');
      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        _fees = data.map((json) => Fee.fromJson(json)).toList();
      } else {
        _errorMessage = 'Failed to load fees';
      }
    } catch (e) {
      _errorMessage = 'Error fetching fees';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> fetchMyPayments() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiClient.get('/my-payments/');
      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        _myPayments =
            data.map((json) => HabitantPayment.fromJson(json)).toList();
      } else {
        _errorMessage = 'Failed to load payments';
      }
    } catch (e) {
      _errorMessage = 'Error fetching payments';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> fetchSummary() async {
    try {
      final response = await _apiClient.get('/my-payments/summary/');
      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        _summary = PaymentSummary.fromJson(data);
        notifyListeners();
      }
    } catch (_) {}
  }

  Future<void> fetchAllData() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final feesResponse = await _apiClient.get('/fees/');
      if (feesResponse.statusCode == 200) {
        final List<dynamic> data = jsonDecode(feesResponse.body);
        _fees = data.map((json) => Fee.fromJson(json)).toList();
      }

      final paymentsResponse = await _apiClient.get('/my-payments/');
      if (paymentsResponse.statusCode == 200) {
        final List<dynamic> data = jsonDecode(paymentsResponse.body);
        _myPayments =
            data.map((json) => HabitantPayment.fromJson(json)).toList();
      }

      final summaryResponse = await _apiClient.get('/my-payments/summary/');
      if (summaryResponse.statusCode == 200) {
        final data = jsonDecode(summaryResponse.body);
        _summary = PaymentSummary.fromJson(data);
      }
    } catch (e) {
      _errorMessage = 'Error fetching data';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }
}
