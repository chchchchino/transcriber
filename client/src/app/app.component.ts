import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup, Validators, ReactiveFormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule],
  templateUrl: './app.component.html',
  styleUrl: './app.component.css'
})
export class AppComponent implements OnInit {
  title = 'Clinical Visit Assistant';
  visitForm!: FormGroup;
  submittedData: any = null;
  showSuccess = false;

  constructor(private fb: FormBuilder) {}

  ngOnInit() {
    this.initForm();
  }

  initForm() {
    this.visitForm = this.fb.group({
      // Patient Demographics
      patientName: ['', [Validators.required]],
      dob: ['', [Validators.required]],
      gender: ['', [Validators.required]],
      
      // Visit Details
      visitDate: ['', [Validators.required]],
      providerName: ['', [Validators.required]],
      
      // Vitals
      bpSystolic: ['', [Validators.required, Validators.min(50), Validators.max(250)]],
      bpDiastolic: ['', [Validators.required, Validators.min(30), Validators.max(150)]],
      heartRate: ['', [Validators.required, Validators.min(30), Validators.max(220)]],
      temperature: ['', [Validators.required, Validators.min(90), Validators.max(110)]],
      respiratoryRate: ['', [Validators.required, Validators.min(5), Validators.max(60)]],
      spo2: ['', [Validators.required, Validators.min(50), Validators.max(100)]],
      
      // Clinical Notes
      chiefComplaint: ['', [Validators.required]],
      subjective: ['', [Validators.required]],
      objective: ['', [Validators.required]],
      assessment: ['', [Validators.required]],
      plan: ['', [Validators.required]]
    });
  }

  onSubmit() {
    if (this.visitForm.valid) {
      this.submittedData = this.visitForm.value;
      this.showSuccess = true;
      console.log('Form Submitted successfully:', this.submittedData);
      
      // Scroll to success banner or log output
      setTimeout(() => {
        const element = document.getElementById('successAlert');
        if (element) {
          element.scrollIntoView({ behavior: 'smooth' });
        }
      }, 100);
    } else {
      // Mark all controls as touched to trigger validation displays
      this.visitForm.markAllAsTouched();
    }
  }

  resetForm() {
    this.visitForm.reset({
      gender: '',
      visitDate: '',
      dob: ''
    });
    this.submittedData = null;
    this.showSuccess = false;
  }
}
