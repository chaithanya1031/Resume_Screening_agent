from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent


@CrewBase
class SmartRecruitment():
    """Smart Recruitment Crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    agents_config='config/agents.yaml'
    tasks_config='config/tasks.yaml'
    # ---------------- AGENTS ---------------- #

    @agent
    def resume_screening_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['resume_screening_specialist'],
            verbose=True
        )

    @agent
    def skill_matching_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['skill_matching_analyst'],
            verbose=True
        )

    @agent
    def experience_evaluation_expert(self) -> Agent:
        return Agent(
            config=self.agents_config['experience_evaluation_expert'],
            verbose=True
        )


    @agent
    def interview_question_designer(self) -> Agent:
        from smart_recruitment.tools.interview_tool import ask_interview_question
        return Agent(
            config=self.agents_config['interview_question_designer'],
            tools=[ask_interview_question],
            verbose=True
        )

    @agent
    def candidate_ranking_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['candidate_ranking_specialist'],
            verbose=True
        )

    @agent
    def recruitment_report_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config['recruitment_report_analyst'],
            verbose=True
        )

    # ---------------- TASKS ---------------- #

    @task
    def resume_screening_task(self) -> Task:
        return Task(
            config=self.tasks_config['resume_screening_task']
        )

    @task
    def skill_matching_task(self) -> Task:
        return Task(
            config=self.tasks_config['skill_matching_task'],
            context=[self.resume_screening_task()]
        )

    @task
    def experience_evaluation_task(self) -> Task:
        return Task(
            config=self.tasks_config['experience_evaluation_task'],
            context=[self.resume_screening_task()]
        )



    @task
    def interview_question_generation_task(self) -> Task:
        return Task(
            config=self.tasks_config['interview_question_generation_task'],
            context=[
                self.skill_matching_task(),
                self.experience_evaluation_task()
            ]
        )

    @task
    def candidate_ranking_task(self) -> Task:
        return Task(
            config=self.tasks_config['candidate_ranking_task'],
            context=[
                self.skill_matching_task(),
                self.experience_evaluation_task(),
                self.interview_question_generation_task()
            ]
        )

    @task
    def recruitment_report_task(self) -> Task:
        return Task(
            config=self.tasks_config['recruitment_report_task'],
            context=[
                self.resume_screening_task(),
                self.skill_matching_task(),
                self.experience_evaluation_task(),
                self.candidate_ranking_task()
            ],
            output_file="recruitment_report.md"
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            max_rpm=10
        )