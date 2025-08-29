from pydantic import BaseModel
from connection import config
import asyncio
import rich
from agents import Agent, Runner, function_tool, RunContextWrapper

class StudentProfile(BaseModel):
    student_id: int | str
    student_name: str
    current_semester: int
    total_courses: int

student_profile = StudentProfile(
    student_id="STU-1234",
    student_name="Touseef",
    current_semester=3,
    total_courses=4
)

@function_tool
def get_student_profile_info(wrapper:RunContextWrapper[StudentProfile]):
    return( f'My Student Profile Info: '
            f'1. Student Id: {wrapper.context.student_id} '
            f'2. Student Name: {wrapper.context.student_name} '
            f'3. Current Semester: {wrapper.context.current_semester} '
            f'4. Total Courses: {wrapper.context.total_courses} '
    )

my_agent = Agent(
    name="Agent",
    instructions="you are helpfull assistant. your task is to provide Student Profile info. Always call the tool function",
    tools=[get_student_profile_info]
)

async def main():
    result = await Runner.run(
        my_agent,
        "Give me complete Student Profile Detail.",
        # "What is the Student Name?",
        run_config=config,
        context=student_profile
    )
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())