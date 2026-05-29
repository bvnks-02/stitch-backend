import 'dart:convert';
import 'package:flutter/material.dart';
import '../core/api_client.dart';
import '../models/conversation.dart';

class MessagesProvider with ChangeNotifier {
  final ApiClient _apiClient = ApiClient();
  List<Conversation> _conversations = [];
  List<ChatMessage> _messages = [];
  bool _isLoading = false;
  String? _errorMessage;

  List<Conversation> get conversations => _conversations;
  List<ChatMessage> get messages => _messages;
  bool get isLoading => _isLoading;
  String? get errorMessage => _errorMessage;

  void setApiToken(String token) {
    _apiClient.setAuthToken(token);
  }

  Future<void> fetchConversations() async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response = await _apiClient.get('/conversations/');
      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        _conversations =
            data.map((json) => Conversation.fromJson(json)).toList();
      } else {
        _errorMessage = 'Failed to load conversations';
      }
    } catch (e) {
      _errorMessage = 'Error loading conversations';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<void> fetchMessages(int conversationId) async {
    _isLoading = true;
    _errorMessage = null;
    notifyListeners();

    try {
      final response =
          await _apiClient.get('/conversations/$conversationId/messages/');
      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        _messages = data.map((json) => ChatMessage.fromJson(json)).toList();
      } else {
        _errorMessage = 'Failed to load messages';
      }
    } catch (e) {
      _errorMessage = 'Error loading messages';
    } finally {
      _isLoading = false;
      notifyListeners();
    }
  }

  Future<bool> sendMessage(int conversationId, String content) async {
    try {
      final response = await _apiClient.post(
        '/conversations/$conversationId/messages/',
        body: {'content': content},
      );
      if (response.statusCode == 201) {
        await fetchMessages(conversationId);
        return true;
      }
    } catch (_) {}
    return false;
  }

  Future<void> markAsRead(int conversationId) async {
    try {
      await _apiClient.post(
        '/conversations/$conversationId/read/',
      );
    } catch (_) {}
  }
}
