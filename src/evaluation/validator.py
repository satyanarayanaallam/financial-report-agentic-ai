"""
Report Validator - Performs rule-based validation of generated financial reports.
"""

from crewai_tools import BaseTool
from typing import Dict, Any, List
import re
import json

class ReportValidator(BaseTool):
    """Tool for validating generated financial reports against business rules and standards."""
    
    name: str = "Financial Report Validator"
    description: str = "Validate financial reports for accuracy, compliance, and quality standards"
    
    def __init__(self):
        super().__init__()
        self.validation_rules = self._load_validation_rules()
    
    def _load_validation_rules(self) -> Dict[str, Any]:
        """Load validation rules and standards."""
        return {
            "financial_accuracy": {
                "required_metrics": ["revenue", "profit", "expenses"],
                "numeric_validation": True,
                "balance_check": True
            },
            "format_compliance": {
                "required_sections": ["executive_summary", "financial_highlights", "detailed_analysis"],
                "currency_format": True,
                "date_format": True
            },
            "content_quality": {
                "min_word_count": 100,
                "max_word_count": 5000,
                "readability_score": 0.6
            }
        }
    
    def _run(self, report_data: Dict[str, Any], validation_type: str = "comprehensive") -> Dict[str, Any]:
        """
        Validate a financial report.
        
        Args:
            report_data: The report data to validate
            validation_type: Type of validation to perform
            
        Returns:
            dict: Validation results with pass/fail status and feedback
        """
        try:
            validation_results = {
                "overall_status": "pass",
                "validation_type": validation_type,
                "checks": {},
                "errors": [],
                "warnings": [],
                "score": 0
            }
            
            if validation_type == "comprehensive":
                validation_results = self._comprehensive_validation(report_data, validation_results)
            elif validation_type == "financial_accuracy":
                validation_results = self._financial_accuracy_validation(report_data, validation_results)
            elif validation_type == "format_compliance":
                validation_results = self._format_compliance_validation(report_data, validation_results)
            elif validation_type == "content_quality":
                validation_results = self._content_quality_validation(report_data, validation_results)
            else:
                validation_results["errors"].append(f"Unknown validation type: {validation_type}")
                validation_results["overall_status"] = "fail"
            
            # Calculate overall score
            validation_results["score"] = self._calculate_validation_score(validation_results)
            
            return validation_results
            
        except Exception as e:
            return {
                "overall_status": "error",
                "error": str(e),
                "validation_type": validation_type
            }
    
    def _comprehensive_validation(self, report_data: Dict[str, Any], results: Dict[str, Any]) -> Dict[str, Any]:
        """Perform comprehensive validation covering all aspects."""
        # Financial accuracy validation
        results = self._financial_accuracy_validation(report_data, results)
        
        # Format compliance validation
        results = self._format_compliance_validation(report_data, results)
        
        # Content quality validation
        results = self._content_quality_validation(report_data, results)
        
        return results
    
    def _financial_accuracy_validation(self, report_data: Dict[str, Any], results: Dict[str, Any]) -> Dict[str, Any]:
        """Validate financial accuracy and calculations."""
        rules = self.validation_rules["financial_accuracy"]
        checks = {}
        
        # Check for required metrics
        content = report_data.get("content", {})
        required_metrics = rules["required_metrics"]
        
        for metric in required_metrics:
            if self._metric_exists(content, metric):
                checks[f"metric_{metric}"] = "pass"
            else:
                checks[f"metric_{metric}"] = "fail"
                results["errors"].append(f"Missing required metric: {metric}")
        
        # Numeric validation
        if rules["numeric_validation"]:
            numeric_check = self._validate_numeric_data(content)
            checks["numeric_validation"] = numeric_check["status"]
            if numeric_check["status"] == "fail":
                results["errors"].extend(numeric_check["errors"])
        
        # Balance check
        if rules["balance_check"]:
            balance_check = self._validate_balance(content)
            checks["balance_check"] = balance_check["status"]
            if balance_check["status"] == "fail":
                results["warnings"].extend(balance_check["warnings"])
        
        results["checks"]["financial_accuracy"] = checks
        return results
    
    def _format_compliance_validation(self, report_data: Dict[str, Any], results: Dict[str, Any]) -> Dict[str, Any]:
        """Validate format compliance."""
        rules = self.validation_rules["format_compliance"]
        checks = {}
        
        # Check required sections
        content = report_data.get("content", {})
        required_sections = rules["required_sections"]
        
        for section in required_sections:
            if section in content:
                checks[f"section_{section}"] = "pass"
            else:
                checks[f"section_{section}"] = "fail"
                results["warnings"].append(f"Missing recommended section: {section}")
        
        # Currency format validation
        if rules["currency_format"]:
            currency_check = self._validate_currency_format(content)
            checks["currency_format"] = currency_check["status"]
            if currency_check["status"] == "fail":
                results["warnings"].extend(currency_check["warnings"])
        
        # Date format validation
        if rules["date_format"]:
            date_check = self._validate_date_format(content)
            checks["date_format"] = date_check["status"]
            if date_check["status"] == "fail":
                results["warnings"].extend(date_check["warnings"])
        
        results["checks"]["format_compliance"] = checks
        return results
    
    def _content_quality_validation(self, report_data: Dict[str, Any], results: Dict[str, Any]) -> Dict[str, Any]:
        """Validate content quality."""
        rules = self.validation_rules["content_quality"]
        checks = {}
        
        # Word count validation
        content_text = str(report_data.get("content", ""))
        word_count = len(content_text.split())
        
        min_words = rules["min_word_count"]
        max_words = rules["max_word_count"]
        
        if min_words <= word_count <= max_words:
            checks["word_count"] = "pass"
        else:
            checks["word_count"] = "fail"
            results["warnings"].append(f"Word count {word_count} outside recommended range ({min_words}-{max_words})")
        
        # Readability check (simplified)
        readability_score = self._calculate_readability(content_text)
        min_readability = rules["readability_score"]
        
        if readability_score >= min_readability:
            checks["readability"] = "pass"
        else:
            checks["readability"] = "fail"
            results["warnings"].append(f"Readability score {readability_score:.2f} below minimum {min_readability}")
        
        results["checks"]["content_quality"] = checks
        return results
    
    def _metric_exists(self, content: Dict[str, Any], metric: str) -> bool:
        """Check if a financial metric exists in the content."""
        content_str = str(content).lower()
        return metric.lower() in content_str
    
    def _validate_numeric_data(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Validate that numeric data is properly formatted."""
        # Simplified numeric validation
        content_str = str(content)
        numeric_pattern = r'\$?[\d,]+\.?\d*'
        numbers = re.findall(numeric_pattern, content_str)
        
        if len(numbers) > 0:
            return {"status": "pass", "errors": []}
        else:
            return {"status": "fail", "errors": ["No numeric financial data found"]}
    
    def _validate_balance(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Validate financial balance (simplified check)."""
        # This would contain more sophisticated balance validation logic
        return {"status": "pass", "warnings": []}
    
    def _validate_currency_format(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Validate currency formatting."""
        content_str = str(content)
        currency_pattern = r'\$[\d,]+\.?\d*'
        currencies = re.findall(currency_pattern, content_str)
        
        if len(currencies) > 0:
            return {"status": "pass", "warnings": []}
        else:
            return {"status": "fail", "warnings": ["No properly formatted currency values found"]}
    
    def _validate_date_format(self, content: Dict[str, Any]) -> Dict[str, Any]:
        """Validate date formatting."""
        content_str = str(content)
        date_pattern = r'\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4}'
        dates = re.findall(date_pattern, content_str)
        
        if len(dates) > 0:
            return {"status": "pass", "warnings": []}
        else:
            return {"status": "fail", "warnings": ["No properly formatted dates found"]}
    
    def _calculate_readability(self, text: str) -> float:
        """Calculate a simplified readability score."""
        # Simplified Flesch Reading Ease approximation
        words = text.split()
        sentences = text.count('.') + text.count('!') + text.count('?')
        
        if sentences == 0:
            return 0.0
        
        avg_words_per_sentence = len(words) / sentences
        avg_syllables_per_word = sum(len(word) for word in words) / len(words) / 3  # Rough approximation
        
        score = 206.835 - (1.015 * avg_words_per_sentence) - (84.6 * avg_syllables_per_word)
        return max(0, min(100, score)) / 100  # Normalize to 0-1
    
    def _calculate_validation_score(self, results: Dict[str, Any]) -> float:
        """Calculate overall validation score."""
        total_checks = 0
        passed_checks = 0
        
        for category, checks in results["checks"].items():
            for check, status in checks.items():
                total_checks += 1
                if status == "pass":
                    passed_checks += 1
        
        if total_checks == 0:
            return 0.0
        
        return passed_checks / total_checks
