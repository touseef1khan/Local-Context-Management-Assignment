from pydantic import BaseModel
from connection import config
import asyncio
import rich
from agents import Agent, Runner, function_tool, RunContextWrapper

class LibraryBook(BaseModel):
    book_id: int | str
    book_title: str
    author_name: str
    is_available: bool

library_book = LibraryBook(
    book_id="BOOK-1234",
    book_title="Python Programming",
    author_name="John Smith",
    is_available=True
)

@function_tool
def get_library_info(wrapper:RunContextWrapper[LibraryBook]):
    return( f'My Library Book Info: '
            f'1. Book Id: {wrapper.context.book_id}'
            f'2. Book Title: {wrapper.context.book_title}'
            f'3. Author Name: {wrapper.context.author_name}'
            f'4. Is Avaiable: {wrapper.context.is_available}'
    )

my_agent = Agent(
    name="Agent",
    instructions="you are helpfull assistant. your task is to provide Library book info. Always call the tool function",
    tools=[get_library_info]
)

async def main():
    result = await Runner.run(
        my_agent,
        # "Give me complete my Library Book Detail.",
        "What is the Book Name?",
        run_config=config,
        context=library_book
    )
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())