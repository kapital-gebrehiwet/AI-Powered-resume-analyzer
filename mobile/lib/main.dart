/**
 * Main Entry Point for Flutter App
 * 
 * LEARNING: This file initializes the app and sets up:
 * - Firebase
 * - State management (Provider)
 * - App theme
 * - Navigation
 */

import 'package:flutter/material.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:provider/provider.dart';
import 'screens/login_screen.dart';
import 'screens/home_screen.dart';
import 'services/auth_service.dart';

void main() async {
  // Ensure Flutter bindings are initialized
  WidgetsFlutterBinding.ensureInitialized();
  
  // Initialize Firebase
  // NOTE: You need to configure Firebase first!
  // Run: flutterfire configure
  // Or manually add firebase_options.dart
  try {
    await Firebase.initializeApp(
      // If you used flutterfire configure, it will use firebase_options.dart automatically
      // Otherwise, you may need to provide options manually
    );
    print("✅ Firebase initialized successfully");
  } catch (e) {
    print("⚠️ Firebase initialization error: $e");
    print("Please configure Firebase first (see SETUP_GUIDE.md)");
    print("Run: flutterfire configure");
    // App will still run, but auth features won't work
  }
  
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return ChangeNotifierProvider(
      // Provide AuthService to entire app
      create: (_) => AuthService(),
      child: MaterialApp(
        title: 'Resume Analyzer',
        debugShowCheckedModeBanner: false,
        theme: ThemeData(
          // Modern, professional color scheme
          primarySwatch: Colors.blue,
          primaryColor: const Color(0xFF2196F3),
          colorScheme: ColorScheme.fromSeed(
            seedColor: const Color(0xFF2196F3),
            brightness: Brightness.light,
          ),
          useMaterial3: true,
          // Card theme
          cardTheme: CardTheme(
            elevation: 2,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(12),
            ),
          ),
          // App bar theme
          appBarTheme: const AppBarTheme(
            centerTitle: true,
            elevation: 0,
          ),
        ),
        home: const AuthWrapper(),
      ),
    );
  }
}

/**
 * AuthWrapper - Decides which screen to show based on auth state
 * 
 * LEARNING: This widget listens to auth state changes and
 * automatically navigates between login and home screens.
 */
class AuthWrapper extends StatelessWidget {
  const AuthWrapper({super.key});

  @override
  Widget build(BuildContext context) {
    return Consumer<AuthService>(
      builder: (context, authService, _) {
        // Show loading while checking auth state
        if (authService.isLoading) {
          return const Scaffold(
            body: Center(
              child: CircularProgressIndicator(),
            ),
          );
        }
        
        // If user is logged in, show home screen
        // Otherwise, show login screen
        return authService.currentUser != null
            ? const HomeScreen()
            : const LoginScreen();
      },
    );
  }
}

