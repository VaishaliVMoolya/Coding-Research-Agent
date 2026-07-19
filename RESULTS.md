# Results

## Objective

Develop an AI agent capable of reading a public GitHub repository and answering natural language questions regarding its implementation.

---

## Repository Used

```
https://github.com/tiangolo/fastapi
```

---

## Example 1

### Question

```
What is this project about?
```

### Output Summary

The agent correctly identified FastAPI as a modern Python web framework and summarized its major capabilities using repository documentation.

---

## Example 2

### Question

```
Where are routes defined?
```

### Output Summary

The agent analyzed the repository documentation and explained how routes are defined using FastAPI decorators while referencing relevant repository context.

---

## Example 3

### Question

```
Does this repository contain tests?
```

### Output Summary

The agent detected testing support by identifying GitHub workflow files and documentation references related to testing.

---

## Features Implemented

- GitHub repository reader
- README extraction
- Repository file search
- Source file retrieval
- Gemini integration
- Tool logging
- Maximum iteration limit
- File size restriction
- Command-line interface

---

## Limitations

- Public repositories only
- Keyword-based file selection
- Single-turn interaction
- No semantic code search

---

## Conclusion

The Coding Research Agent successfully demonstrates a modular AI agent capable of collecting repository context through tool execution and generating repository-aware answers using a large language model. The implementation satisfies the assignment requirements while maintaining a clean, extensible architecture.