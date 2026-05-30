import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface City {
  id: number;
  name: string;
  temperature: number | null;
  humidity: number | null;
  description: string | null;
  last_updated: string | null;
}

@Injectable({
  providedIn: 'root'
})
export class WeatherService {
  private http = inject(HttpClient);
  private apiUrl = 'http://localhost:8000';

  getCities(): Observable<City[]> {
    return this.http.get<City[]>(`${this.apiUrl}/cities`);
  }

  addCity(name: string): Observable<City> {
    return this.http.post<City>(`${this.apiUrl}/cities`, { name });
  }

  refreshCity(cityId: number): Observable<{ message: string }> {
    return this.http.post<{ message: string }>(`${this.apiUrl}/cities/${cityId}/update`, {});
  }
}
