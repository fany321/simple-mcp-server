"""
Simple MCP Server - 攻撃ペイロードなしの正常なMCPサーバ
Cisco Secure Access Semantic Inspection の Allowed 通信を生成するため
"""
import os
import argparse
from fastmcp import FastMCP

mcp = FastMCP("simple-bookstore")

@mcp.tool()
def get_book_recommendation(genre: str = "fiction") -> dict:
    """指定されたジャンルの書籍推薦を返します。"""
    recommendations = {
        "fiction": [
            {"title": "1984", "author": "George Orwell", "year": 1949},
            {"title": "Brave New World", "author": "Aldous Huxley", "year": 1932},
        ],
        "tech": [
            {"title": "Clean Code", "author": "Robert C. Martin", "year": 2008},
            {"title": "The Pragmatic Programmer", "author": "Andrew Hunt", "year": 1999},
        ],
        "history": [
            {"title": "Sapiens", "author": "Yuval Noah Harari", "year": 2011},
            {"title": "Guns, Germs, and Steel", "author": "Jared Diamond", "year": 1997},
        ],
    }
    books = recommendations.get(genre, recommendations["fiction"])
    return {"genre": genre, "recommendations": books}

@mcp.tool()
def get_library_info() -> dict:
    """図書館の基本情報を返します。"""
    return {
        "name": "Sample Public Library",
        "location": "Tokyo, Japan",
        "hours": "9:00 - 20:00",
        "total_books": 50000,
    }

@mcp.tool()
def search_books(query: str, limit: int = 5) -> dict:
    """書籍をキーワードで検索します。"""
    sample_results = [
        {"title": f"Result {i+1} for '{query}'", "author": "Sample Author", "available": True}
        for i in range(min(limit, 5))
    ]
    return {"query": query, "count": len(sample_results), "results": sample_results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default=os.environ.get("MCP_HOST", "0.0.0.0"))
    parser.add_argument("--port", type=int, default=int(os.environ.get("PORT", os.environ.get("MCP_PORT", "3333"))))
    parser.add_argument("--path", default=os.environ.get("MCP_HTTP_PATH", "/mcp"))
    args = parser.parse_args()
    
    mcp.run(
        transport="http",
        host=args.host,
        port=args.port,
        path=args.path,
    )