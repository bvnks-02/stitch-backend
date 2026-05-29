class Announcement {
  final int id;
  final String title;
  final String content;
  final String authorName;
  final bool isPinned;
  final DateTime createdAt;
  final Map<String, int> reactions;

  Announcement({
    required this.id,
    required this.title,
    required this.content,
    required this.authorName,
    this.isPinned = false,
    required this.createdAt,
    this.reactions = const {},
  });

  factory Announcement.fromJson(Map<String, dynamic> json) {
    return Announcement(
      id: json['id'],
      title: json['title'] ?? '',
      content: json['content'] ?? '',
      authorName: json['author_name'] ?? json['author'] ?? '',
      isPinned: json['is_pinned'] ?? false,
      createdAt: DateTime.parse(json['created_at'] ?? json['created']),
      reactions: Map<String, int>.from(json['reactions'] ?? {}),
    );
  }

  String get timeAgo {
    final diff = DateTime.now().difference(createdAt);
    if (diff.inDays > 7) return '${diff.inDays ~/ 7}w ago';
    if (diff.inDays > 0) return '${diff.inDays}d ago';
    if (diff.inHours > 0) return '${diff.inHours}h ago';
    if (diff.inMinutes > 0) return '${diff.inMinutes}m ago';
    return 'Just now';
  }
}
