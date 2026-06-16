import re

class CrisprSafetyEngine:
    def __init__(self, target_genome: str):
        self.genome = target_genome.upper()

    def calculate_gc_content(self, sequence: str) -> float:
        g_count = sequence.count('G')
        c_count = sequence.count('C')
        return round(((g_count + c_count) / len(sequence)) * 100, 2)

    def find_grna_candidates(self) -> list:
        candidates = []
        pam_pattern = re.compile(r'(?=([A-Z]{20})[A-Z]GG)')
        
        for match in pam_pattern.finditer(self.genome):
            spacer = match.group(1)
            pam_start = match.start() + 20
            pam_seq = self.genome[pam_start:pam_start+3]
            
            gc = self.calculate_gc_content(spacer)
            status = "Optimal" if 40.0 <= gc <= 60.0 else "Sub-optimal Efficiency"
            
            candidates.append({
                "spacer": spacer, "pam": pam_seq, "position": match.start(),
                "gc_content": gc, "efficiency_status": status
            })
        return candidates

    def calculate_mismatches(self, seq1: str, seq2: str) -> int:
        return sum(1 for a, b in zip(seq1, seq2) if a != b)

    def scan_off_targets(self, spacer: str, max_mismatches: int = 3) -> list:
        off_targets = []
        spacer_len = len(spacer)
        
        for i in range(len(self.genome) - spacer_len - 3):
            window = self.genome[i:i+spacer_len]
            pam_check = self.genome[i+spacer_len:i+spacer_len+3]
            
            if pam_check.endswith("GG"):
                mismatches = self.calculate_mismatches(spacer, window)
                if mismatches == 0: 
                    continue
                if mismatches <= max_mismatches:
                    off_targets.append({
                        "off_target_seq": window,
                        "mismatches": mismatches,
                        "risk_level": "High Risk" if mismatches <= 1 else "Moderate Risk"
                    })
        return off_targets