class User {
  final int id;
  final String fullName;
  final String email;
  final String role;
  final String? property;
  final String? apartmentNumber;
  final String? buildingBlock;

  User({
    required this.id,
    required this.fullName,
    required this.email,
    this.role = 'habitants',
    this.property,
    this.apartmentNumber,
    this.buildingBlock,
  });

  factory User.fromJson(Map<String, dynamic> json) {
    return User(
      id: json['id'],
      fullName: json['full_name'] ?? json['username'] ?? '',
      email: json['email'] ?? '',
      role: json['role'] ?? 'habitants',
      property: json['property_name'] ?? json['property'],
      apartmentNumber: json['apartment_number'],
      buildingBlock: json['building_block'],
    );
  }

  String get initials {
    final parts = fullName.split(' ');
    if (parts.length >= 2) {
      return '${parts[0][0]}${parts[1][0]}'.toUpperCase();
    }
    return fullName.isNotEmpty ? fullName[0].toUpperCase() : '?';
  }
}
