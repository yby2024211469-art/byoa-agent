from PyPDF2 import PdfReader


def read_pdf(file_path):
    """
    Read text from a PDF file.
    """

    try:
        reader = PdfReader(file_path)

        text = ""

        for page in reader.pages:
            text += page.extract_text()

        return text[:3000]

    except Exception as e:
        return f"Error reading PDF: {str(e)}"


from ddgs import DDGS


def web_search(query):
    """
    Real web search using DDGS
    """

    try:

        results = []

        with DDGS() as ddgs:

            search_results = ddgs.text(
                query,
                max_results=5
            )

            for r in search_results:

                title = r.get("title", "")
                body = r.get("body", "")
                link = r.get("href", "")

                results.append(
                    f"Title: {title}\n"
                    f"Snippet: {body}\n"
                    f"Link: {link}\n"
                )

        return "\n".join(results)

    except Exception as e:

        return f"Web search error: {str(e)}"