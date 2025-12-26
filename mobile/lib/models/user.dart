/**
 * User Model
 * 
 * Represents a user in the app
 */

class AppUser {
  final String uid;
  final String? email;
  final String? displayName;

  AppUser({
    required this.uid,
    this.email,
    this.displayName,
  });
}

