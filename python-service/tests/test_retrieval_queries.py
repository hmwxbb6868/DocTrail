from core.retrieval_queries import retrieval_queries


def test_numbered_questions_keep_document_title_and_each_subject():
    question = "只依据《示例条例》，列出上下限：① 企业隐瞒收入；② 单位印制票据；③ 哪些情形属于例外？"
    assert retrieval_queries(question) == [
        "《示例条例》 企业隐瞒收入",
        "《示例条例》 单位印制票据",
        "《示例条例》 哪些情形属于例外？",
        question,
    ]


def test_ordinary_question_stays_one_query():
    question = "请解释网络连接的建立过程。"
    assert retrieval_queries(question) == [question]


def test_numbered_lines_and_bounded_fan_out():
    question = "根据《示例指南》回答\n" + "\n".join(f"{i}. 第{i}个问题" for i in range(1, 10))
    queries = retrieval_queries(question)
    assert len(queries) == 7
    assert queries[0] == "《示例指南》 第1个问题"
    assert queries[-1] == question
