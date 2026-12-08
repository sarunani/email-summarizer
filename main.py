
import argparse
from dotenv import load_dotenv

from email_reader import read_email
from summarizer import EmailSummarizer


def main():
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="AI-powered Email Summarizer"
    )

    parser.add_argument(
        "--file",
        default="sample_email.txt",
        help="Path to the email text file"
    )

    args = parser.parse_args()

    try:
        email_content = read_email(args.file)

        summarizer = EmailSummarizer()

        print("\nProcessing email...\n")

        summary = summarizer.summarize(email_content)

        print("=" * 60)
        print("EMAIL SUMMARY")
        print("=" * 60)
        print(summary)
        print("=" * 60)

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")

    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
