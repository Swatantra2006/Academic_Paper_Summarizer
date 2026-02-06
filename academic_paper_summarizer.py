
"""
Academic Paper Summarizer using ScaleDown
Compresses academic papers while preserving key insights and findings.
"""

import os
from pathlib import Path
import scaledown
from scaledown import ScaleDownCompressor


class AcademicPaperSummarizer:
    """
    A tool to compress and summarize academic papers using ScaleDown's
    context compression API.
    """
    
    def __init__(self, compression_rate="auto", target_model="gpt-4o", api_key=None):
        """
        Initialize the summarizer with ScaleDown compressor.
        
        Args:
            compression_rate: Target compression rate (default: "auto")
            target_model: Target LLM model for optimization (default: "gpt-4o")
            api_key: ScaleDown API key (optional, will check environment if not provided)
        """
        # Set API key
        if api_key:
            scaledown.set_api_key(api_key)
        elif os.environ.get('SCALEDOWN_API_KEY'):
            scaledown.set_api_key(os.environ.get('SCALEDOWN_API_KEY'))
        else:
            raise ValueError("API key required..")
        
        self.compressor = ScaleDownCompressor(
            target_model=target_model,
            rate=compression_rate
        )
    
    def load_paper(self, file_path):
        """
        Load academic paper from file.
        
        Args:
            file_path: Path to the paper (txt, md, or similar text format)
            
        Returns:
            str: Paper content
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Paper not found: {file_path}")
        
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    
    def summarize_paper(self, paper_text, focus_area=None):
        """
        Compress and summarize an academic paper.
        
        Args:
            paper_text: Full text of the academic paper
            focus_area: Optional specific area to focus on (e.g., "methodology", 
                       "results", "conclusions")
            
        Returns:
            dict: Compressed summary with metrics
        """
        # Construct prompt based on focus area
        if focus_area:
            prompt = f"""Summarize this academic paper with emphasis on the {focus_area}. 
            Include: key contributions, methodology, main findings, and implications."""
        else:
            prompt = """Provide a comprehensive academic summary including:
            - Main research question and objectives
            - Key methodology and approach
            - Principal findings and results
            - Contributions to the field
            - Limitations and future work"""
        
        # Compress using ScaleDown
        result = self.compressor.compress(
            context=paper_text,
            prompt=prompt
        )
        
        # Return the compressed prompt
        return {
            'summary': str(result)
        }
    
    def batch_summarize(self, paper_paths, focus_area=None):
        """
        Summarize multiple papers at once.
        
        Args:
            paper_paths: List of file paths to papers
            focus_area: Optional focus area for all papers
            
        Returns:
            list: List of summaries with metrics
        """
        summaries = []
        for path in paper_paths:
            try:
                paper = self.load_paper(path)
                summary = self.summarize_paper(paper, focus_area)
                summaries.append({
                    'file': path,
                    'summary': summary
                })
            except Exception as e:
                summaries.append({
                    'file': path,
                    'error': str(e)
                })
        
        return summaries
    
    def generate_comparative_summary(self, papers_dict):
        """
        Generate a comparative analysis of multiple papers.
        
        Args:
            papers_dict: Dictionary with {paper_name: paper_text}
            
        Returns:
            dict: Comparative summary with metrics
        """
        # Combine all papers into a single context
        combined_context = "\n\n".join([
            f"=== Paper: {name} ===\n{text}"
            for name, text in papers_dict.items()
        ])
        
        prompt = """Compare and contrast these academic papers:
        - Common themes and research questions
        - Methodological approaches and differences
        - Contrasting or complementary findings
        - Overall contribution to the field
        Provide a synthesized comparative analysis."""
        
        result = self.compressor.compress(
            context=combined_context,
            prompt=prompt
        )
        
        return {
            'comparative_summary': str(result),
            'papers_analyzed': len(papers_dict)
        }



def get_paper_from_user():
    """
    Interactive function to get academic paper from user.
    
    Returns:
        str: Paper text
    """
    print("\n" + "="*60)
    print("  ACADEMIC PAPER SUMMARIZER")
    print("="*60)
    print("\nHow would you like to provide your paper?\n")
    print("1. Paste the paper text directly")
    print("2. Provide a file path")
    print("3. Exit")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        print("\n📄 Paste your paper text below.")
        print("(Press Ctrl+D on Mac/Linux or Ctrl+Z on Windows when done)\n")
        print("-" * 60)
        
        lines = []
        try:
            while True:
                line = input()
                lines.append(line)
        except EOFError:
            pass
        
        paper_text = "\n".join(lines)
        if not paper_text.strip():
            print("\n⚠️  No text entered. Please try again.")
            return get_paper_from_user()
        
        return paper_text
    
    elif choice == "2":
        file_path = input("\n📁 Enter the file path: ").strip()
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            print(f"\n❌ File not found: {file_path}")
            retry = input("Try again? (y/n): ").strip().lower()
            if retry == 'y':
                return get_paper_from_user()
            else:
                exit(0)
        except Exception as e:
            print(f"\n❌ Error reading file: {e}")
            exit(1)
    
    elif choice == "3":
        print("\n👋 Goodbye!")
        exit(0)
    
    else:
        print("\n⚠️  Invalid choice. Please try again.")
        return get_paper_from_user()


def get_focus_area():
    """
    Ask user if they want a focused summary.
    
    Returns:
        str or None: Focus area
    """
    print("\n" + "-" * 60)
    print("Would you like to focus on a specific aspect?\n")
    print("1. General summary (default)")
    print("2. Methodology")
    print("3. Results")
    print("4. Conclusions")
    print("5. Background/Literature Review")
    print("6. Limitations")
    print("7. Custom focus area")
    
    choice = input("\nEnter your choice (1-7): ").strip()
    
    focus_map = {
        "1": None,
        "2": "methodology",
        "3": "results",
        "4": "conclusions",
        "5": "background",
        "6": "limitations"
    }
    
    if choice in focus_map:
        return focus_map[choice]
    elif choice == "7":
        custom = input("Enter your custom focus area: ").strip()
        return custom if custom else None
    else:
        print("Invalid choice. Using general summary.")
        return None


def main():
    """
    Main interactive program for academic paper summarization
    """
    # Check for API key
    api_key = os.environ.get('SCALEDOWN_API_KEY')
    
    if not api_key:
        print("\n⚠️  SCALEDOWN_API_KEY not found!")
        print("Please set it using: export SCALEDOWN_API_KEY='sk-your-key'")
        api_key = input("\nOr enter your API key now: ").strip()
        if not api_key:
            print("❌ API key required. Exiting.")
            exit(1)
    
    try:
        # Initialize summarizer with API key
        summarizer = AcademicPaperSummarizer(api_key=api_key)
        
        # Get paper from user
        paper_text = get_paper_from_user()
        
        # Get focus area preference
        focus_area = get_focus_area()
        
        # Show processing message
        print("\n" + "="*60)
        print("🔄 Processing your paper with ScaleDown...")
        print("="*60)
        
        # Generate summary
        result = summarizer.summarize_paper(paper_text, focus_area)
        
        # Display results
        print("\n" + "="*60)
        print("✨ COMPRESSED SUMMARY")
        print("="*60)
        print(f"\n{result['summary']}\n")
        print("="*60)
        
        # Ask if user wants to process another paper
        print("\n")
        another = input("Would you like to summarize another paper? (y/n): ").strip().lower()
        if another == 'y':
            main()
        else:
            print("\n👋 Thank you for using Academic Paper Summarizer!")
    
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted. Goodbye!")
        exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Please check your API key and try again.")
        exit(1)


if __name__ == "__main__":
    main()