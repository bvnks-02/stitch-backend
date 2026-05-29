class Fee {
  final int id;
  final String title;
  final String categoryName;
  final String iconName;
  final double amount;
  final DateTime dueDate;
  final String status;
  final double collectionRate;

  Fee({
    required this.id,
    required this.title,
    required this.categoryName,
    required this.iconName,
    required this.amount,
    required this.dueDate,
    required this.status,
    required this.collectionRate,
  });

  factory Fee.fromJson(Map<String, dynamic> json) {
    return Fee(
      id: json['id'],
      title: json['title'],
      categoryName: json['category_name'] ?? '',
      iconName: json['icon_name'] ?? 'default_icon',
      amount: (json['amount'] ?? 0).toDouble(),
      dueDate: DateTime.parse(json['due_date']),
      status: json['status'],
      collectionRate: (json['collection_rate'] ?? 0).toDouble(),
    );
  }

  bool get isActive => status == 'active';
  bool get isOverdue => status == 'overdue';
  bool get isClosed => status == 'closed';

  String get collectionLabel =>
      '${collectionRate.toStringAsFixed(1)}% Collected';
}

class HabitantPayment {
  final int id;
  final String status;
  final double amount;
  final DateTime paymentDate;
  final String title;

  HabitantPayment({
    required this.id,
    required this.status,
    required this.amount,
    required this.paymentDate,
    required this.title,
  });

  factory HabitantPayment.fromJson(Map<String, dynamic> json) {
    return HabitantPayment(
      id: json['id'],
      status: json['status'],
      amount: (json['amount'] ?? 0).toDouble(),
      paymentDate: DateTime.parse(json['payment_date']),
      title: json['fee_title'] ?? json['title'] ?? 'Payment',
    );
  }

  bool get isPaid => status.toLowerCase() == 'paid';
  bool get isPending => status.toLowerCase() == 'pending';
  bool get isOverdue => status.toLowerCase() == 'overdue';
}

class PaymentSummary {
  final double totalDue;
  final double totalPaid;
  final double totalPending;
  final double overdueAmount;

  PaymentSummary({
    this.totalDue = 0,
    this.totalPaid = 0,
    this.totalPending = 0,
    this.overdueAmount = 0,
  });

  factory PaymentSummary.fromJson(Map<String, dynamic> json) {
    return PaymentSummary(
      totalDue: (json['total_due'] ?? 0).toDouble(),
      totalPaid: (json['total_paid'] ?? 0).toDouble(),
      totalPending: (json['total_pending'] ?? 0).toDouble(),
      overdueAmount: (json['overdue_amount'] ?? 0).toDouble(),
    );
  }

  double get paidRatio => totalDue > 0 ? totalPaid / totalDue : 0;
}
