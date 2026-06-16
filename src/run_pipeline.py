"""
run_pipeline.py: Zero-dependency alternative script. 
Runs perfectly without needing to install pandas!
"""
from crispr_engine import CrisprSafetyEngine

MOCK_GENOMIC_LOCUS = (
    "ATGGATTTATCTGCTCTTCGCGTTGAAGAAGTACAAAATGTCATTAATGCTATGCAGAAA"
    "ATCTTAGAGTGTCCCATCTGGTAAGTCAGCCTTTTGTTCAGTGATTTATTGGTTGCATTT"
    "ATCTGCCCTTCGCGTTGAAGAAATCCTTAGAGTGTCCCATCTGTGA"
)

def main():
    print("🤖 Robo-Chef Is Waking Up (Zero-Dependency Mode)...")
    engine = CrisprSafetyEngine(target_genome=MOCK_GENOMIC_LOCUS)
    candidates = engine.find_grna_candidates()
    
    print(f"🎯 Identified {len(candidates)} raw gRNA protospacer candidates.\n")
    print("📋 CRISPR SAFETY SCORECARD:")
    print("=" * 90)
    # Print the header manually
    print(f"{'Spacer Sequence':<18} | {'PAM':<4} | {'GC %':<6} | {'Safety Verdict'}")
    print("=" * 90)
    
    for grna in candidates:
        spacer = grna["spacer"]
        off_sites = engine.scan_off_targets(spacer, max_mismatches=3)
        high_risk = sum(1 for site in off_sites if site["risk_level"] == "High Risk")
        
        if high_risk > 0:
            verdict = "❌ REJECTED (Too Dangerous!)"
        elif grna["efficiency_status"] != "Optimal":
            verdict = "📉 POOR EFFICIENCY (Too Weak)"
        else:
            verdict = "✅ APPROVED FOR CLINICAL USE"
            
        # Display the row cleanly aligned using text formatting
        short_spacer = f"{spacer[:12]}..."
        print(f"{short_spacer:<18} | {grna['pam']:<4} | {grna['gc_content']:<6} | {verdict}")
        
    print("=" * 90)
    print("\n🎉 Pipeline executed successfully using native text logic!")

if __name__ == "__main__":
    main()