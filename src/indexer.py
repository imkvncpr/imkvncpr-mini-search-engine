from collections import defaultdict
from typing import List, Dict, Any, Tuple
import os
import re

class Posting:
    """Class representing a posting in the inverted index."""
    
    def __init__(self, doc_id: str, frequency: int, positions: List[int] = None):
        self.doc_id = doc_id
        self.frequency = frequency
        self.positions = positions if positions is not None else []  # FIX: Use the parameter
        
    def __repr__(self):
        return f"Posting(doc_id={self.doc_id}, frequency={self.frequency})"  # FIX: Typo "frequncy"

# FIX: Unindent - InvertedIndex should NOT be inside Posting class!
class InvertedIndex:
    """
    Core inverted index data structure
    
    Data Structure: 
        - self.index is a dict mapping: word -> List[Posting]
        - This is essentially a HashMap with ArrayList values
    """
    
    def __init__(self):
        # Using defaultdict for cleaner code, but under the hood it's a regular dict
        self.index: Dict[str, List[Posting]] = defaultdict(list)
        self.documents: Dict[str, str] = {}
        self.doc_lengths: Dict[str, int] = {}
        
        self.stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
            'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
            'could', 'should', 'may', 'might', 'must', 'can', 'this', 'that',
            'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they'
        }
        
    def tokenize(self, text: str) -> List[str]:
        """
        Simple tokenization: split text into words
        
        TODO for students: Improve this!
        - Convert to lowercase
        - Remove punctuation
        - Maybe remove stop words?
        """
        text = text.lower()
        
        text = text.translate(str.maketrans('', '', '.,!?;"\'()[]{}<>'))  # Remove punctuation.
        
        # FIX: Remove space in regex pattern
        words = re.findall(r'\b\w+\b', text.lower())
        
        words = [words for words in words if words not in self.stop_words]
        return words
    
    def add_document(self, doc_id: str, content: str, track_positions: bool = False):
        """
        Add a document to the index
        
        Args:
            doc_id: Unique identifier (usually filename)
            content: The document text
            track_positions: If True, store word positions (needed for phrase search)
        
        Data Structure Operations:
        - Tokenizing creates a list (dynamic array)
        - Frequency counting uses a dict (hash table)
        - Adding to postings list uses list.append (O(1) amortized)
        """
        self.documents[doc_id] = content
        
        # FIX: Variable should be plural 'words'
        words = self.tokenize(content)
        self.doc_lengths[doc_id] = len(words)
        
        # Count word frequencies and track positions
        word_freq: Dict[str, int] = defaultdict(int)
        word_positions: Dict[str, List[int]] = defaultdict(list)
        
        # FIX: Iterate over 'words' not 'word'
        for position, word in enumerate(words):
            word_freq[word] += 1
            if track_positions:
                word_positions[word].append(position)
        
        # Add postings to the inverted index
        for word, freq in word_freq.items():
            positions = word_positions[word] if track_positions else None
            # FIX: Capital 'P' for Posting class
            posting = Posting(doc_id, freq, positions)
            self.index[word].append(posting)
    
    # FIX: Unindent these methods - they should be at class level, not inside add_document
    def get_postings(self, word: str) -> List[Posting]:
        """
        Get all postings for a word
    
        Time Complexity: O(1) average case (hash table lookup)
        """
        word = word.lower()
        return self.index.get(word, [])
    
    def get_vocabulary(self) -> List[str]:
        """Return all unique words in the index"""
        return list(self.index.keys())
    
    def __len__(self) -> int:
        """Return number of unique words indexed"""
        return len(self.index)
    
    def __repr__(self) -> str:
        return f"InvertedIndex(words={len(self.index)}, docs={len(self.documents)})"


class DocumentIndexer:
    """
    Handles reading files from a directory and building the index
    """
    def __init__(self):
        self.index = InvertedIndex()
        
    def index_directory(self, directory: str, extensions: Tuple[str, ...] = ('.txt', '.md')):  # FIX: Added dot before 'md'
        """
        Index all text files in a directory
        
        Args:
            directory: Path to folder containing documents
            extensions: File extensions to index
        """
        if not os.path.isdir(directory):
            raise ValueError(f"Directory not found: {directory}")  # FIX: Typo "Directoy"
        
        file_count = 0
        for filename in os.listdir(directory):
            if filename.endswith(extensions):
                filepath = os.path.join(directory, filename)
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                    # Use filename as doc_id (you could use full path too)
                    # FIX: Changed add_documents to add_document (singular)
                    self.index.add_document(filename, content, track_positions=True)
                    file_count += 1
                    print(f"Indexed: {filename}")
                
                except Exception as e:
                    # FIX: Changed "Error index" to "Error indexing"
                    print(f"Error indexing {filename}: {e}")
                    
        print("\nIndexing complete!")  
        print(f"Files indexed: {file_count}")
        print(f"Unique words: {len(self.index)}")
        print(f"Total documents: {len(self.index.documents)}")
        
        return self.index
    

if __name__ == "__main__":
    # Phase 1A: Test tokenization improvements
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
    
    # Phase 1B: Test with hardcoded documents (full indexing)
    print("\n=== Phase 1B: Document Indexing Test ===\n")
    index2 = InvertedIndex()
    
    index2.add_document("doc1", "Hash tables are important data structures for fast lookups")
    index2.add_document("doc2", "Linked lists and hash tables are fundamental")
    index2.add_document("doc3", "Binary trees and data structures are essential")
    
    print(f"Index Stats: {index2}")
    print(f"Vocabulary size: {len(index2.get_vocabulary())} words")
    print(f"Documents indexed: {len(index2.documents)}\n")
    
    # Test searching
    print("--- Search Tests ---")
    
    test_words = ["hash", "data", "structures", "the"]
    for word in test_words:
        postings = index2.get_postings(word)
        if postings:
            print(f"\nWord '{word}': found in {len(postings)} document(s)")
            for posting in postings:
                print(f"  → {posting}")
        else:
            print(f"\nWord '{word}': not found (filtered as stop word or not present)")
    
    # Show full vocabulary
    print("--- Full Vocabulary ---")
    vocab = sorted(index2.get_vocabulary())
    print(f"Words in index: {vocab}")
    
    # Phase 2: Test with actual files (uncomment when you have files)
    print("\n\n=== Phase 2: File Indexing Test ===")
    print("(Uncomment the code below when you have files in ../data/notes/)\n")
    
    # Uncomment these lines when ready:
    # indexer = DocumentIndexer()
    # file_index = indexer.index_directory("../data/notes/")
    # 
    # # Test searching in files
    # print("\n--- File Search Test ---")
    # search_word = "python"  # Change this to a word you expect in your files
    # results = file_index.get_postings(search_word)
    # print(f"Search for '{search_word}': {len(results)} result(s)")
    # for posting in results:
    #     print(f"  → Found in: {posting.doc_id} (freq: {posting.frequency})")

                
                
                
    
            
        

        

