import {Injectable} from '@angular/core';
import {HttpClient} from '@angular/common/http';
import {Observable} from 'rxjs';
import {LanguageService} from '../language.service';

/**
 * The site used to be served by an Express + MongoDB backend. It is now a fully static site
 * (GitHub Pages), so every former API call is mapped to a pre-generated JSON file under
 * assets/api/<lang>/ with exactly the same response shape ({status, data}).
 *
 *   profile/about               -> assets/api/<lang>/profile_about.json
 *   article/all/videogame,app   -> assets/api/<lang>/article_all_videogame_app.json
 *   article/id/<id>             -> assets/api/<lang>/article/<id>.json
 */
@Injectable({
    providedIn: 'root'
})
export class APIService {
    public baseUrl = '/assets/api/';
    constructor(private http: HttpClient, private language: LanguageService) {
    }

    get(url: string): Observable<any> {
        return this.http.get(`${this.baseUrl}${this.language.currentLanguage}/${APIService.toFile(url)}.json`);
    }

    private static toFile(url: string): string {
        const articlePrefix = 'article/id/';
        if (url.startsWith(articlePrefix)) {
            return 'article/' + url.substring(articlePrefix.length).replace(/[^a-zA-Z0-9]/g, '');
        }

        return url.replace(/\/+$/, '').replace(/[\/,]/g, '_');
    }
}
