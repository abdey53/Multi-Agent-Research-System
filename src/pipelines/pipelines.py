from src.agents.agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

MAX_CONTEXT_CHARS = 1800


def research_pipeline(topic: str, on_step=None) -> dict:
    state = {}

    def notify(step: int, status: str):
        if on_step:
            on_step(step, status)

    # search agent working
    notify(1, "running")
    print("\n"+" ="*50)
    print("step 1 - search agent is working ...")
    print("="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
    }) 
    state["search_results"] = search_result['messages'][-1].content
    print('\n search result', state['search_results'])    
    notify(1, "done")

    # step 2 - reader agent
    notify(2, "running")
    print("\n"+" ="*50)
    print("step 2 - reader agent is scraping top resources")
    print("="*50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user", f"Based on the following search results about '{topic}',"
        f"pick the most relevant URL and scrape it for deeper content.\n\n"
        f"search result: \n{state['search_results'][:800]}"
        )]
   })

    state['scraped_content'] = reader_result['messages'][-1].content
    print("\nscraped content: \n", state['scraped_content'])
    notify(2, "done")

    # step 3 - writer chain
    notify(3, "running")
    print("\n" + " =" * 50)
    print("step 3 - Writer is drafting the report ...")
    print("=" * 50)

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results'][:MAX_CONTEXT_CHARS]} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content'][:MAX_CONTEXT_CHARS]}"
    )

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\n Final Report\n", state['report'])
    notify(3, "done")

    # critic report
    notify(4, "running")
    print("\n" + " =" * 50)
    print("step 4 - critic is reviewing the report ")
    print("=" * 50)

    state["feedback"] = critic_chain.invoke({
        "report": state['report']
    })

    print("\n critic report \n", state['feedback'])
    notify(4, "done")

    return state


    