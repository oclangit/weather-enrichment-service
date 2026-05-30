import { Component, OnInit, inject } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { City, WeatherService } from '../../services/weather.service';

@Component({
  selector: 'app-city-list',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './city-list.component.html',
  styleUrl: './city-list.component.css'
})
export class CityListComponent implements OnInit {
  private weatherService = inject(WeatherService);

  cities: City[] = [];
  cityName = '';
  loading = false;
  submitting = false;
  error = '';
  refreshingIds = new Set<number>();

  ngOnInit(): void {
    this.loadCities();
  }

  loadCities(): void {
    this.loading = true;
    this.error = '';

    this.weatherService.getCities().subscribe({
      next: (cities) => {
        this.cities = cities;
        this.loading = false;
      },
      error: () => {
        this.error = 'Failed to load cities.';
        this.loading = false;
      }
    });
  }

  addCity(): void {
    const trimmedName = this.cityName.trim();
    if (!trimmedName) return;

    this.submitting = true;
    this.error = '';

    this.weatherService.addCity(trimmedName).subscribe({
      next: () => {
        this.cityName = '';
        this.submitting = false;
        this.loadCities();
        setTimeout(() => this.loadCities(), 2000);
      },
      error: (err) => {
        this.error = err?.error?.detail || 'Failed to add city.';
        this.submitting = false;
      }
    });
  }

  refreshWeather(cityId: number): void {
    this.refreshingIds.add(cityId);
    this.error = '';

    this.weatherService.refreshCity(cityId).subscribe({
      next: () => {
        setTimeout(() => {
          this.loadCities();
          this.refreshingIds.delete(cityId);
        }, 2000);
      },
      error: () => {
        this.error = 'Failed to refresh weather.';
        this.refreshingIds.delete(cityId);
      }
    });
  }

  isRefreshing(cityId: number): boolean {
    return this.refreshingIds.has(cityId);
  }
}
