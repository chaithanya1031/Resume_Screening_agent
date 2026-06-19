#!/usr/bin/env python
import sys
import warnings

# Monkey-patch to prevent injection of the unsupported cache_breakpoint flag for Groq
try:
    import crewai.llms.cache as _crewai_cache
    _crewai_cache.mark_cache_breakpoint = lambda msg: msg
except Exception:
    pass

from smart_recruitment.crew import SmartRecruitment

from smart_recruitment.tools.pdf_reader_tool import extract_text_from_pdf
warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():

    try:

        resume_text = extract_text_from_pdf(
            "data/resume.pdf"
        )

        job_description = """
        Position: Machine Learning Engineer

        Requirements:
        - Python
        - Machine Learning
        - Deep Learning
        - SQL
        - Data Analysis
        - Model Deployment

        Preferred:
        - AWS
        - TensorFlow
        - NLP Experience

        Experience:
        0-2 years
        """

        inputs = {
            "resume": resume_text,
            "job_description": job_description,
            "job_role": "Machine Learning Engineer",
            "company_name": "ABC Technologies"
        }

        result = SmartRecruitment().crew().kickoff(
            inputs=inputs
        )

        print(result)

    except Exception as e:
        raise Exception(
            f"An error occurred while running the crew: {e}"
        )
# def train():
#     """
#     Train the crew for a given number of iterations.
#     """
#     inputs = {
#         "topic": "AI LLMs",
#         'current_year': str(datetime.now().year)
#     }
#     try:
#         SmartRecruitment().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

#     except Exception as e:
#         raise Exception(f"An error occurred while training the crew: {e}")

# def replay():
#     """
#     Replay the crew execution from a specific task.
#     """
#     try:
#         SmartRecruitment().crew().replay(task_id=sys.argv[1])

#     except Exception as e:
#         raise Exception(f"An error occurred while replaying the crew: {e}")

# def test():
#     """
#     Test the crew execution and returns the results.
#     """
#     inputs = {
#         "topic": "AI LLMs",
#         "current_year": str(datetime.now().year)
#     }

#     try:
#         SmartRecruitment().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

#     except Exception as e:
#         raise Exception(f"An error occurred while testing the crew: {e}")

# def run_with_trigger():
#     """
#     Run the crew with trigger payload.
#     """
#     import json

#     if len(sys.argv) < 2:
#         raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

#     try:
#         trigger_payload = json.loads(sys.argv[1])
#     except json.JSONDecodeError:
#         raise Exception("Invalid JSON payload provided as argument")

#     inputs = {
#         "crewai_trigger_payload": trigger_payload,
#         "topic": "",
#         "current_year": ""
#     }

#     try:
#         result = SmartRecruitment().crew().kickoff(inputs=inputs)
#         return result
#     except Exception as e:
#         raise Exception(f"An error occurred while running the crew with trigger: {e}")
