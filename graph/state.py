from typing import TypedDict, Optional

class GraphState(TypedDict):
    # Mode yang dipilih user
    mode: str                    
    # Path file PDF
    pdf_a: Optional[str]         
    pdf_b: Optional[str]         
    # Hasil ekstrak teks dari PDF
    text_a: Optional[str]        
    text_b: Optional[str]       
    # Hasil pemrosesan
    analysis: Optional[str]      
    summary: Optional[str]       
    verdict: Optional[str]       
    recommendation: Optional[str] 
    # Q&A
    question: Optional[str]      
    answer: Optional[str]        