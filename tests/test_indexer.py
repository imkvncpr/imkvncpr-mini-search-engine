"""
Test suite for the Mini Search Engine
Tests tokenization, indexing, and search functionality
"""

import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.indexer import InvertedIndex, DocumentIndexer


def test_tokenization():
    """Test the tokenize method improvements"""
    print("=== Phase 1A: Tokenization Test ===\n")
    index = InvertedIndex()
    
    test_cases = [
        "The quick brown fox!",
        "Data structures and algorithms.",
        "Hash tables are the best!",
        "It's a test-case, isn't it?"
    ]
    
    for test_text in test_cases:
        tokens = index.tokenize(test_text)
        print(f"Input:  '{test_text}'")
        print(f"Output: {tokens}")
        print(f"Count:  {len(tokens)} words\n")


def test_document_indexing():
    """Test indexing hardcoded documents"""
    print("\n=== Phase 1B: Document Indexing Test ===\n")
    index = InvertedIndex()
    
    # Add test documents
    index.add_document("doc1", "Hash tables are important data structures for fast lookups")
    index.add_document("doc2", "Linked lists and hash tables are fundamental")
    index.add_document("doc3", "Binary trees and data structures are essential")
    
    # Display statistics
    print(f"Index Stats: {index}")
    print(f"Vocabulary size: {len(index.get_vocabulary())} words")
    print(f"Documents indexed: {len(index.documents)}\n")
    
    # Test searching
    print("--- Search Tests ---")
    test_words = ["hash", "data", "structures", "the"]
    
    for word in test_words:
        postings = index.get_postings(word)
        if postings:
            print(f"\nWord '{word}': found in {len(postings)} document(s)")
            for posting in postings:
                print(f"  → {posting}")
        else:
            print(f"\nWord '{word}': not found (filtered as stop word or not present)")
    
    # Show full vocabulary
    print("\n--- Full Vocabulary ---")
    vocab = sorted(index.get_vocabulary())
    print(f"Words in index: {vocab}")
    
    return index


def test_file_indexing():
    """Test indexing actual files"""
    print("\n\n=== Phase 2: File Indexing Test ===\n")
    
    indexer = DocumentIndexer()
    
    try:
        file_index = indexer.index_directory("../data/notes/")
        
        # Test searching in files
        print("\n--- File Search Test ---")
        test_words = ["hash", "linked", "trees", "python", "complexity"]
        
        for search_word in test_words:
            results = file_index.get_postings(search_word)
            if results:
                print(f"\nSearch for '{search_word}': {len(results)} result(s)")
                for posting in results:
                    print(f"  → Found in: {posting.doc_id} (freq: {posting.frequency})")
            else:
                print(f"\nSearch for '{search_word}': No results")
        
        return file_index
        
    except ValueError as e:
        print(f"Error: {e}")
        print("Make sure you have created the ../data/notes/ directory with .txt files")
        return None


def run_all_tests():
    """Run all test suites"""
    print("=" * 60)
    print("MINI SEARCH ENGINE - TEST SUITE")
    print("=" * 60)
    
    # Run each test
    test_tokenization()
    test_document_indexing()
    test_file_indexing()
    
    print("\n" + "=" * 60)
    print("ALL TESTS COMPLETE")
    print("=" * 60)


if __name__ == "__main__":
    run_all_tests()