/**
 * API Service - Handles communication with backend
 * 
 * LEARNING: This service:
 * - Makes HTTP requests to our FastAPI backend
 * - Handles file uploads (multipart/form-data)
 * - Parses JSON responses
 * - Handles errors gracefully
 */

import 'dart:io';
import 'package:dio/dio.dart';
import '../models/resume_analysis.dart';

class ApiService {
  // IMPORTANT: Update this URL based on your setup
  // For Android emulator: http://10.0.2.2:8000
  // For iOS simulator: http://localhost:8000
  // For physical device: http://YOUR_COMPUTER_IP:8000
  static const String BASE_URL = 'http://10.0.2.2:8000';
  
  final Dio _dio = Dio();

  ApiService() {
    // Configure Dio with base settings
    _dio.options.baseUrl = BASE_URL;
    _dio.options.connectTimeout = const Duration(seconds: 30);
    _dio.options.receiveTimeout = const Duration(seconds: 30);
    
    // Add logging interceptor (useful for debugging)
    _dio.interceptors.add(LogInterceptor(
      requestBody: true,
      responseBody: true,
    ));
  }

  /**
   * Analyze a resume PDF file
   * 
   * LEARNING: This method:
   * 1. Creates a FormData object (for multipart upload)
   * 2. Adds the PDF file
   * 3. Adds optional job description and title
   * 4. Sends POST request
   * 5. Parses JSON response into ResumeAnalysis object
   */
  Future<ResumeAnalysis> analyzeResume({
    required File pdfFile,
    String? jobDescription,
    String? jobTitle,
  }) async {
    try {
      // Create form data for file upload
      FormData formData = FormData.fromMap({
        'file': await MultipartFile.fromFile(
          pdfFile.path,
          filename: pdfFile.path.split('/').last,
        ),
        if (jobDescription != null && jobDescription.isNotEmpty)
          'job_description': jobDescription,
        if (jobTitle != null && jobTitle.isNotEmpty) 'job_title': jobTitle,
      });

      // Make POST request
      Response response = await _dio.post(
        '/analyze',
        data: formData,
        options: Options(
          headers: {
            'Content-Type': 'multipart/form-data',
          },
        ),
      );

      // Parse response
      if (response.statusCode == 200) {
        return ResumeAnalysis.fromJson(response.data);
      } else {
        throw Exception('Failed to analyze resume: ${response.statusMessage}');
      }
    } on DioException catch (e) {
      // Handle Dio-specific errors
      if (e.response != null) {
        throw Exception(
          'Server error: ${e.response?.data['detail'] ?? e.message}',
        );
      } else if (e.type == DioExceptionType.connectionTimeout ||
          e.type == DioExceptionType.receiveTimeout) {
        throw Exception('Connection timeout. Please check your internet connection.');
      } else if (e.type == DioExceptionType.connectionError) {
        throw Exception(
          'Could not connect to server. Make sure the backend is running at $BASE_URL',
        );
      } else {
        throw Exception('Network error: ${e.message}');
      }
    } catch (e) {
      throw Exception('Unexpected error: $e');
    }
  }

  /**
   * Health check - test if backend is reachable
   */
  Future<bool> checkHealth() async {
    try {
      Response response = await _dio.get('/health');
      return response.statusCode == 200;
    } catch (e) {
      return false;
    }
  }
}

