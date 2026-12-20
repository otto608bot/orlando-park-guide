'use client';

import { useState } from 'react';
import type { Ride } from '@/lib/sanity-types';
import { getParkSlug, getRideImageSrc } from '@/lib/ride-images';

interface RidePhotoProps {
  ride: Ride;
  alt?: string;
  /** Extra class on the placeholder when no image is available or the file fails to load. */
  placeholderClassName?: string;
}

/**
 * Ride thumbnail that never shows a broken image. Missing or failed
 * files fall back to a tidy park-colored placeholder.
 */
export default function RidePhoto({ ride, alt, placeholderClassName }: RidePhotoProps) {
  const src = getRideImageSrc(ride);
  const [failed, setFailed] = useState(false);
  const parkSlug = getParkSlug(ride.park);
  const placeholderClass =
    placeholderClassName ||
    `ride-image-placeholder img-placeholder--${parkSlug}`;

  if (!src || failed) {
    return (
      <div className={placeholderClass} aria-hidden="true">
        <span>🎢</span>
      </div>
    );
  }

  return (
    <img
      src={src}
      alt={alt ?? ride.name}
      loading="lazy"
      decoding="async"
      onError={() => setFailed(true)}
    />
  );
}
