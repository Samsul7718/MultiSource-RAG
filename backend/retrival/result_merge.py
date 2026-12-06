
def merge_results(local_results=None, api_results=None):
    """
    Combine results from local documents and external APIs.
    """

    merged_results = []

    # Process local document results
    for doc in local_results or []:
        merged_results.append({
            "source_type": "local_document",
            "source_name": doc.metadata.get(
                "source_name", "Unknown"
            ),
            "content": doc.page_content,
            "metadata": doc.metadata,
        })

    # Process external API results
    if api_results is not None:
        merged_results.append({
            "source_type": "external_api",
            "source_name": api_results.get(
                "source", "External API"
            ),
            "content": api_results.get("weather", {}),
            "metadata": {
                "location": api_results.get("location"),
                "region": api_results.get("region"),
                "country": api_results.get("country"),
                "units": api_results.get("units", {}),
            },
        })

    return merged_results


def format_response(merged_results):
    """
    Format merged results into a readable response.
    """

    if not merged_results:
        return "Sorry, no relevant information was found."

    response = []

    for index, result in enumerate(merged_results, start=1):

        source_type = result["source_type"]
        source_name = result["source_name"]
        content = result["content"]
        metadata = result["metadata"]

        response.append(f"\n--- Result {index} ---")
        response.append(f"Source: {source_name}")

        if source_type == "local_document":
            response.append(f"Information: {content}")

        elif source_type == "external_api":
            response.append(
                f"Location: {metadata.get('location')}, "
                f"{metadata.get('country')}"
            )

            response.append("Current Weather:")

            for key, value in content.items():
                unit = metadata.get("units", {}).get(key, "")
                response.append(f"{key}: {value} {unit}")

    return "\n".join(response)


def process_results(local_results=None, api_results=None):
    """
    Merge retrieved results and prepare the final response.
    """

    merged_results = merge_results(
        local_results=local_results,
        api_results=api_results,
    )

    final_response = format_response(merged_results)

    return {
        "total_results": len(merged_results),
        "sources": list(dict.fromkeys(
            result["source_name"] for result in merged_results
        )),
        "results": merged_results,
        "response": final_response,
    }
   
