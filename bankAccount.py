from pydantic import BaseModel
from connection import config
import asyncio
import rich
from agents import Agent, Runner, function_tool, RunContextWrapper

class BankAccount(BaseModel):
    account_number:int | str
    customer_name: str
    account_balance: float 
    account_type : str

bank_account = BankAccount(
    account_number="ACC-234765",
    customer_name="Touseef",
    account_balance=4500.80,
    account_type="savings"
)

@function_tool
def get_bank_info(wrapper:RunContextWrapper[BankAccount]):
    return( f'My Bank Account Info: '
            f'1. Account Number: {wrapper.context.account_number}'
            f'2. Customer Name: {wrapper.context.customer_name}'
            f'3. Account Balance: {wrapper.context.account_balance}'
            f'4. Account Type: {wrapper.context.account_type}'
    )

my_agent = Agent(
    name="Agent",
    instructions="you are helpfull assistant. your task is to provide bank info. Always call the tool function",
    tools=[get_bank_info]
)

async def main():
    result = await Runner.run(
        my_agent,
        "Give me complete my bank account detail.",
        run_config=config,
        context=bank_account
    )
    rich.print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())