---
layout: page
title: fun
permalink: /fun/
description: Films, games, climbing, and everything else.
nav: true
nav_order: 4
---

<!--
  Recently watched: generated from my Letterboxd RSS feed at build time by bin/fetch_letterboxd.py
  (the site rebuilds daily). Concert diary: entries in _data/concerts.yml, photos in assets/img/fun/.
-->

## Recently watched

{% assign films = site.data.letterboxd %}
{% if films and films.size > 0 %}

<div class="lb-grid">
  {% for film in films limit: 8 %}
    <a class="lb-film" href="{{ film.link }}" title="{{ film.title | escape }} ({{ film.year }})">
      {% if film.poster %}<img src="{{ film.poster }}" alt="Poster for {{ film.title | escape }}" loading="lazy">{% endif %}
      <div class="lb-meta">
        <div class="lb-title">{{ film.title }} <span class="lb-year">{{ film.year }}</span></div>
        <div class="lb-rating">
          <span class="lb-stars">{{ film.stars }}</span>
          {% if film.liked %}<span class="lb-like" title="Liked">♥</span>{% endif %}
          {% if film.rewatch %}<span class="lb-rewatch" title="Rewatch">↻</span>{% endif %}
        </div>
        {% if film.review != '' and film.spoilers == false %}
          <div class="lb-review">“{{ film.review | truncate: 110 }}”</div>
        {% elsif film.spoilers %}
          <div class="lb-review lb-spoiler">Review contains spoilers</div>
        {% endif %}
      </div>
    </a>
  {% endfor %}
</div>

<p class="lb-more">More on <a href="https://letterboxd.com/niiharder/">Letterboxd</a>.</p>
{% else %}
I log everything I watch on <a href="https://letterboxd.com/niiharder/">Letterboxd</a>.
{% endif %}

## Puzzles

I really enjoy solving puzzles. One of my favorite activities is [Puzzled Pint](https://puzzledpint.org/), where you meet up on the second Tuesday of the month to solve themed puzzles at a local bar. I also enjoy puzzle hunts, and have attempted a few with my friends [Quin](https://qabarr.com/) and [Molly](https://mollywolfson.github.io/), and with my sister [Roohi](https://roohidalal.github.io/)!

## CCAPP's Declassified Columbus Survival Guide

<!-- Your intro text goes here. Places live in _data/columbus_guide.yml. -->

A running list of favorite spots in Columbus, put together by me, Will Luzsack, and many other CCAPP people. Click a pin or a name for details, and the category buttons to show or hide them. Columbus is a surprisingly fun place!

{% include columbus_map.liquid %}

## Concert diary

{% assign concerts = site.data.concerts | default: "" %}
{% if concerts != "" and concerts.size > 0 %}
{% assign dated = concerts | where_exp: "c", "c.date" | sort: "date" | reverse %}
{% assign undated = concerts | where_exp: "c", "c.date == nil" %}
{% assign by_year = dated | group_by_exp: "c", "c.date | date: '%Y-%m-%d' | slice: 0, 4" %}

{% for group in by_year %}
<h3 class="gig-year">{{ group.name }}</h3>
<div class="gig-grid">
  {% for c in group.items %}{% include gig_card.liquid gig=c %}{% endfor %}
</div>
{% endfor %}

{% if undated.size > 0 %}
<h3 class="gig-year">{% if dated.size > 0 %}Date TBD{% endif %}</h3>
<div class="gig-grid">
  {% for c in undated %}{% include gig_card.liquid gig=c %}{% endfor %}
</div>
{% endif %}
{% endif %}

<style>
  .cbus-legend {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin: 0.75rem 0;
  }
  .cbus-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.2rem 0.7rem;
    border: 1px solid var(--global-divider-color);
    border-radius: 999px;
    background: transparent;
    color: var(--global-text-color);
    font-size: 0.85rem;
    cursor: pointer;
  }
  .cbus-chip[aria-pressed="false"] {
    opacity: 0.4;
  }
  .cbus-dot {
    display: inline-block;
    width: 0.7rem;
    height: 0.7rem;
    border-radius: 50%;
    border: 1px solid #fff;
    margin-right: 0.35rem;
    vertical-align: baseline;
  }
  .cbus-chip .cbus-dot {
    margin-right: 0;
  }
  .cbus-map {
    height: 460px;
    border-radius: 6px;
    border: 1px solid var(--global-divider-color);
    z-index: 0;
  }
  html[data-theme="dark"] .cbus-map .leaflet-tile-pane {
    filter: invert(1) hue-rotate(180deg) brightness(0.9) contrast(0.9);
  }
  .cbus-map .leaflet-popup-content {
    color: #222;
  }
  .cbus-list {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(210px, 1fr));
    gap: 0.5rem 1.5rem;
    margin: 1.25rem 0 2rem;
    font-size: 0.9rem;
  }
  .cbus-list h4 {
    font-size: 1rem;
    margin: 0 0 0.3rem;
  }
  .cbus-list ul {
    list-style: none;
    padding: 0;
    margin: 0;
  }
  .cbus-list li {
    margin-bottom: 0.2rem;
  }
  .cbus-off {
    opacity: 0.4;
  }
  .cbus-link {
    padding: 0;
    border: 0;
    background: none;
    color: var(--global-theme-color);
    cursor: pointer;
    text-align: left;
  }
  .cbus-link:hover {
    text-decoration: underline;
  }
  .cbus-closed {
    text-decoration: line-through;
  }
  .cbus-note {
    color: var(--global-text-color-light);
  }
  .lb-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(150px, 1fr));
    gap: 1.25rem;
    margin: 1rem 0;
  }
  .lb-film {
    display: block;
    color: inherit;
    text-decoration: none !important;
  }
  .lb-film img {
    width: 100%;
    aspect-ratio: 2 / 3;
    object-fit: cover;
    border-radius: 6px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.25);
    transition: transform 0.15s ease;
  }
  .lb-film:hover img {
    transform: translateY(-3px);
  }
  .lb-meta {
    margin-top: 0.4rem;
    font-size: 0.85rem;
    line-height: 1.3;
  }
  .lb-title {
    font-weight: 600;
  }
  .lb-year,
  .lb-review {
    color: var(--global-text-color-light);
  }
  .lb-stars {
    color: #00c030; /* Letterboxd green */
    letter-spacing: 1px;
  }
  .lb-like {
    color: #ff8000; /* Letterboxd orange */
    margin-left: 0.25rem;
  }
  .lb-rewatch {
    color: #40bcf4; /* Letterboxd blue */
    margin-left: 0.25rem;
  }
  .lb-review {
    font-style: italic;
    margin-top: 0.2rem;
  }
  .lb-more {
    font-size: 0.9rem;
  }
  .gig-year {
    margin-top: 1.5rem;
  }
  .gig-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(190px, 1fr));
    gap: 1.25rem;
    margin: 0.75rem 0 1.5rem;
  }
  .gig img {
    width: 100%;
    aspect-ratio: 4 / 5;
    object-fit: cover;
    border-radius: 6px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.25);
    cursor: zoom-in;
  }
  .gig-meta {
    margin-top: 0.45rem;
    font-size: 0.85rem;
    line-height: 1.35;
  }
  .gig-artist {
    font-weight: 600;
    font-size: 0.95rem;
  }
  .gig-spotify {
    color: #1db954 !important; /* Spotify green */
    margin-left: 0.3rem;
  }
  .gig-where,
  .gig-date,
  .gig-note {
    color: var(--global-text-color-light);
  }
  .gig-note {
    font-style: italic;
  }
</style>
