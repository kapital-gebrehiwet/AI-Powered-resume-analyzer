/**
 * Resume Analysis Data Model
 * 
 * LEARNING: This class represents the data structure returned
 * from the backend API. It matches the backend's ResumeAnalysisResponse.
 */

class ResumeAnalysis {
  final List<Skill> extractedSkills;
  final int totalSkillsCount;
  final double atsScore;
  final Map<String, dynamic> atsBreakdown;
  final List<MissingKeyword> missingKeywords;
  final int missingKeywordsCount;
  final List<ImprovementSuggestion> improvementSuggestions;
  final String summary;
  final String overallFeedback;

  ResumeAnalysis({
    required this.extractedSkills,
    required this.totalSkillsCount,
    required this.atsScore,
    required this.atsBreakdown,
    required this.missingKeywords,
    required this.missingKeywordsCount,
    required this.improvementSuggestions,
    required this.summary,
    required this.overallFeedback,
  });

  // Convert JSON (from API) to Dart object
  factory ResumeAnalysis.fromJson(Map<String, dynamic> json) {
    return ResumeAnalysis(
      extractedSkills: (json['extracted_skills'] as List)
          .map((skill) => Skill.fromJson(skill))
          .toList(),
      totalSkillsCount: json['total_skills_count'] as int,
      atsScore: (json['ats_score'] as num).toDouble(),
      atsBreakdown: json['ats_breakdown'] as Map<String, dynamic>,
      missingKeywords: (json['missing_keywords'] as List)
          .map((keyword) => MissingKeyword.fromJson(keyword))
          .toList(),
      missingKeywordsCount: json['missing_keywords_count'] as int,
      improvementSuggestions: (json['improvement_suggestions'] as List)
          .map((suggestion) => ImprovementSuggestion.fromJson(suggestion))
          .toList(),
      summary: json['summary'] as String,
      overallFeedback: json['overall_feedback'] as String,
    );
  }
}

class Skill {
  final String name;
  final double confidence;

  Skill({required this.name, required this.confidence});

  factory Skill.fromJson(Map<String, dynamic> json) {
    return Skill(
      name: json['name'] as String,
      confidence: (json['confidence'] as num).toDouble(),
    );
  }
}

class MissingKeyword {
  final String keyword;
  final String importance; // "high", "medium", "low"
  final String suggestion;

  MissingKeyword({
    required this.keyword,
    required this.importance,
    required this.suggestion,
  });

  factory MissingKeyword.fromJson(Map<String, dynamic> json) {
    return MissingKeyword(
      keyword: json['keyword'] as String,
      importance: json['importance'] as String,
      suggestion: json['suggestion'] as String,
    );
  }
}

class ImprovementSuggestion {
  final String category;
  final String message;
  final String priority; // "high", "medium", "low"

  ImprovementSuggestion({
    required this.category,
    required this.message,
    required this.priority,
  });

  factory ImprovementSuggestion.fromJson(Map<String, dynamic> json) {
    return ImprovementSuggestion(
      category: json['category'] as String,
      message: json['message'] as String,
      priority: json['priority'] as String,
    );
  }
}

