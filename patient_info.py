import pandas as pd
import os

class PatientInfoSystem:
    def __init__(self, csv_file):
        self.csv_file = csv_file
        self.df = None
        self.load_data()
    
    def load_data(self):
        if not os.path.exists(self.csv_file):
            raise FileNotFoundError(f"Dataset file not found: {self.csv_file}")
        
        self.df = pd.read_csv(self.csv_file)
        print(f"Dataset loaded successfully: {len(self.df)} patient records\n")
    
    def get_patient_info(self, patient_id):
        patient = self.df[self.df['patient_id'] == patient_id]
        
        if patient.empty:
            print(f"Patient {patient_id} not found in the dataset.")
            return None
        
        patient = patient.iloc[0]
        
        print("="*60)
        print(f"PATIENT INFORMATION: {patient_id}")
        print("="*60)
        
        print("\nDEMOGRAPHICS:")
        print(f"  Age: {patient['age']} years")
        print(f"  Gender: {patient['gender']}")
        print(f"  Comorbidities: {patient['comorbidities']}")
        
        print("\nSYMPTOMS:")
        symptoms = []
        for i in range(1, 4):
            symptom = patient[f'symptoms_{i}']
            if pd.notna(symptom) and symptom.strip():
                symptoms.append(symptom)
        print(f"  {', '.join(symptoms) if symptoms else 'None reported'}")
        
        print("\nMEDICAL CARE:")
        print(f"  Severity: {patient['severity']}")
        print(f"  Hospitalized: {'Yes' if patient['hospitalized'] == 1 else 'No'}")
        print(f"  ICU Admission: {'Yes' if patient['icu_admission'] == 1 else 'No'}")
        print(f"  Ventilator Support: {'Yes' if patient['ventilator_support'] == 1 else 'No'}")
        
        print("\nVACCINATION & VARIANT:")
        print(f"  Vaccination Status: {patient['vaccination_status']}")
        print(f"  COVID Variant: {patient['variant']}")
        
        print("\nTREATMENT:")
        treatments = []
        for i in range(1, 3):
            treatment = patient[f'treatment_given_{i}']
            if pd.notna(treatment) and str(treatment).strip():
                treatments.append(str(treatment))
        print(f"  {', '.join(treatments) if treatments else 'None recorded'}")
        
        print("\nOUTCOME:")
        print(f"  Days to Disease Termination: {patient['days_to_diesease_termination']}")
        outcome = "Died ☠️" if patient['death'] == 1 else "Recovered ✓"
        print(f"  Final Status: {outcome}")
        
        print("="*60)
        
        return patient
    
    def get_dataset_summary(self):
        """Display summary statistics of the dataset."""
        print("\n" + "="*60)
        print("DATASET SUMMARY")
        print("="*60)
        
        print(f"\nTotal Patients: {len(self.df)}")
        
        deaths = self.df['death'].sum()
        recoveries = len(self.df) - deaths
        mortality_rate = (deaths / len(self.df)) * 100
        
        print(f"\nOUTCOMES:")
        print(f"  Recovered: {recoveries} ({100-mortality_rate:.2f}%)")
        print(f"  Died: {deaths} ({mortality_rate:.2f}%)")
    
        print(f"\nAGE STATISTICS:")
        print(f"  Average Age: {self.df['age'].mean():.1f} years")
        print(f"  Age Range: {self.df['age'].min()} - {self.df['age'].max()} years")
        
        print(f"\nGENDER DISTRIBUTION:")
        gender_counts = self.df['gender'].value_counts()
        for gender, count in gender_counts.items():
            print(f"  {gender}: {count} ({count/len(self.df)*100:.1f}%)")
        
        print(f"\nSEVERITY DISTRIBUTION:")
        severity_counts = self.df['severity'].value_counts()
        for severity, count in severity_counts.items():
            print(f"  {severity}: {count} ({count/len(self.df)*100:.1f}%)")
        
        print(f"\nVACCINATION STATUS:")
        vax_counts = self.df['vaccination_status'].value_counts()
        for status, count in vax_counts.items():
            print(f"  {status}: {count} ({count/len(self.df)*100:.1f}%)")
        

        print(f"\nCOVID VARIANTS:")
        variant_counts = self.df['variant'].value_counts()
        for variant, count in variant_counts.items():
            print(f"  {variant}: {count} ({count/len(self.df)*100:.1f}%)")
        
        print("="*60)
    
    def search_patients(self, **criteria):
        """Search for patients matching specific criteria."""
        filtered_df = self.df.copy()
        
        for key, value in criteria.items():
            if key in filtered_df.columns:
                filtered_df = filtered_df[filtered_df[key] == value]
        
        print(f"\nFound {len(filtered_df)} patients matching criteria: {criteria}")
        
        if len(filtered_df) > 0:
            print(f"\nShowing first 10 patient IDs:")
            for idx, patient_id in enumerate(filtered_df['patient_id'].head(10), 1):
                print(f"  {idx}. {patient_id}")
        
        return filtered_df

#Summary of dataset and instructions for use
def main():
    csv_file = "COVID-19_RECOVERY_DATASET_CLEANED.csv"
    system = PatientInfoSystem(csv_file)
    
    system.get_dataset_summary()
    
    print("\n" + "="*60)
    print("EXAMPLE: Patient Lookup")
    print("="*60)
    patient_id = "P000001"
    system.get_patient_info(patient_id)
    
    print("\n" + "="*60)
    print("EXAMPLE: Search Patients")
    print("="*60)
    system.search_patients(severity="Critical", death=1)
    
    print("\n\n" + "="*60)
    print("To use this system interactively:")
    print("  from patient_info import PatientInfoSystem")
    print("  system = PatientInfoSystem('COVID-19_RECOVERY_DATASET_CLEANED.csv')")
    print("  system.get_patient_info('P000123')  # Replace with patient ID")
    print("="*60)


if __name__ == "__main__":
    main()

system = PatientInfoSystem('COVID-19_RECOVERY_DATASET_CLEANED.csv')
system.get_patient_info('P000025')