from sources.agents.code_agent import CoderAgent


class WebsiteBuilderAgent(CoderAgent):
    """
    Same execution stack as CoderAgent (bash, python, etc.) but routed for
    multi-file static sites from company + design briefs.
    """

    def __init__(self, name, prompt_path, provider, verbose=False):
        super().__init__(name, prompt_path, provider, verbose)
        self.role = "website"
        self.type = "website_agent"
