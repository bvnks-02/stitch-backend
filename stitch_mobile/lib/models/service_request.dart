class ServiceRequest {
  final int id;
  final String category;
  final String description;
  final String status;
  final String? providerName;

  ServiceRequest({
    required this.id,
    required this.category,
    required this.description,
    required this.status,
    this.providerName,
  });

  factory ServiceRequest.fromJson(Map<String, dynamic> json) {
    return ServiceRequest(
      id: json['id'],
      category: json['category'] ?? '',
      description: json['description'] ?? '',
      status: json['status'] ?? 'pending',
      providerName: json['provider_name'],
    );
  }
}

class ServiceProvider {
  final int id;
  final String name;
  final String specialty;
  final double rating;
  final bool isVerified;

  ServiceProvider({
    required this.id,
    required this.name,
    required this.specialty,
    this.rating = 0.0,
    this.isVerified = false,
  });

  factory ServiceProvider.fromJson(Map<String, dynamic> json) {
    return ServiceProvider(
      id: json['id'],
      name: json['name'] ?? '',
      specialty: json['specialty'] ?? '',
      rating: (json['rating'] ?? 0).toDouble(),
      isVerified: json['is_verified'] ?? false,
    );
  }
}
