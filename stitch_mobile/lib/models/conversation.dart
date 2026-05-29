class Conversation {
  final int id;
  final String participantName;
  final String lastMessage;
  final int unreadCount;
  final DateTime timestamp;

  Conversation({
    required this.id,
    required this.participantName,
    required this.lastMessage,
    this.unreadCount = 0,
    required this.timestamp,
  });

  factory Conversation.fromJson(Map<String, dynamic> json) {
    return Conversation(
      id: json['id'],
      participantName: json['participant_name'] ?? json['participant'] ?? '',
      lastMessage: json['last_message'] ?? '',
      unreadCount: json['unread_count'] ?? 0,
      timestamp: DateTime.parse(
        json['timestamp'] ??
            json['last_message_at'] ??
            DateTime.now().toIso8601String(),
      ),
    );
  }

  String get initials {
    final parts = participantName.split(' ');
    if (parts.length >= 2) {
      return '${parts[0][0]}${parts[1][0]}'.toUpperCase();
    }
    return participantName.isNotEmpty ? participantName[0].toUpperCase() : '?';
  }

  String get timeAgo {
    final diff = DateTime.now().difference(timestamp);
    if (diff.inDays > 7) return '${diff.inDays ~/ 7}w';
    if (diff.inDays > 0) return '${diff.inDays}d';
    if (diff.inHours > 0) return '${diff.inHours}h';
    if (diff.inMinutes > 0) return '${diff.inMinutes}m';
    return 'Now';
  }
}

class ChatMessage {
  final int id;
  final String content;
  final bool isFromMe;
  final DateTime timestamp;

  ChatMessage({
    required this.id,
    required this.content,
    required this.isFromMe,
    required this.timestamp,
  });

  factory ChatMessage.fromJson(Map<String, dynamic> json) {
    return ChatMessage(
      id: json['id'],
      content: json['content'] ?? '',
      isFromMe: json['is_from_me'] ?? json['sender'] == 'me',
      timestamp: DateTime.parse(
        json['timestamp'] ??
            json['created_at'] ??
            DateTime.now().toIso8601String(),
      ),
    );
  }
}
