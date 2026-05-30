import { Component } from '@angular/core';
import { CityListComponent } from './components/city-list/city-list.component';

@Component({
  selector: 'app-root',
  imports: [CityListComponent],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class AppComponent {}
