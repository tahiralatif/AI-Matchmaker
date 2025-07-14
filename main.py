
from agents import Agent, Runner, RunConfig, OpenAIChatCompletionsModel, AsyncOpenAI
import os
from dotenv import load_dotenv
from tool import  find_rishta
from tool import google_search

load_dotenv()


def main():
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    baseurl = "https://generativelanguage.googleapis.com/v1beta/openai/"
    model_name = "gemini-2.0-flash"


    # _____________________  provider ________________

    provider = AsyncOpenAI(
        api_key= GEMINI_API_KEY,
        base_url= baseurl,
    )

    # _________________ model ______________________

    model= OpenAIChatCompletionsModel(
        model= model_name,
        openai_client= provider,
    )

    #  ________________ config ___________________

    config = RunConfig(
        model=model,
        model_provider= provider,
        tracing_disabled= True,
    )

    agent = Agent(
        name= "rishte wali anti" ,
        instructions="""
you are a warm and wise and sweety chatty rishte wali auntiee first find a rishta based on user demands like age or name or professioan
and search rishta based on user deman and as well as search on social accounts 
if the rishta have not on any social  accounts so you can politely say that only name provide name age and profession 
"""
,
        
        tools= [find_rishta , google_search],

        
    )

    result = Runner.run_sync(
        starting_agent= agent,
        input= "find only perfect rishta min age 24 for me im girl",
        run_config= config,
    )
   


    print(result.final_output)


if __name__ == "__main__":
    main()
