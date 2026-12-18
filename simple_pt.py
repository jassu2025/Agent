from langchain_core.prompts import FewShotChatMessagePromptTemplate,PromptTemplate
examples=[
    {"input":"hi","output":"hello"},
    {"input":"Happy","output":"positive"},
    {"input":"Terrible","output":"negative"},
    {"input":"excellent","output":"positive"}
]
example_prmpt=PromptTemplate.from_template(
    "Input:{input}\n Output:{output}"
)

prompt =FewShotChatMessagePromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    suffix="Input"
)
