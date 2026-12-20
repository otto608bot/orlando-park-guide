import Link from 'next/link';

interface ParkCardProps {
  park: {
    _id: string;
    name: string;
    slug: { current: string };
    description?: string;
    image?: {
      asset: { url: string };
      alt?: string;
    };
  };
}

export default function ParkCard({ park }: ParkCardProps) {
  const parkFit: Record<string, string> = {
    'magic-kingdom': 'Best for: classic first Disney day',
    epcot: 'Best for: mixed ages and slower pacing',
    'hollywood-studios': 'Best for: Star Wars and Toy Story fans',
    'animal-kingdom': 'Best for: animals and a calmer day',
    'universal-studios-florida': 'Best for: older kids and movie fans',
    'islands-of-adventure': 'Best for: thrill-seeking mixed ages',
    'epic-universe': 'Best for: newer lands and bigger thrills',
    'seaworld-orlando': 'Best for: shows, animals, and coasters',
    'legoland-florida': 'Best for: younger builders',
  };
  const parkImages: Record<string, string> = {
    'magic-kingdom': 'Magic-Kingdom.webp',
    'epcot': 'epcot.jpeg',
    'hollywood-studios': 'Hollywood-Studios.jpeg',
    'animal-kingdom': 'animal-kingdom.jpeg',
    'universal-studios-florida': 'Universal-Studios.jpeg',
    'islands-of-adventure': 'islands-of-adventure.webp',
    'epic-universe': 'epic-universe.jpeg',
    'seaworld-orlando': 'sea-world.jpeg',
    'legoland-florida': 'legoland.jpeg',
  };

  const imageSrc = park.image?.asset?.url || `/${parkImages[park.slug.current] || 'Disney-World.webp'}`;
  const altText = park.image?.alt || park.name;

  return (
    <Link href={`/parks/${park.slug.current}`} className="park-card">
      <div className="park-card-image">
        <img src={imageSrc} alt={altText} loading="lazy" decoding="async" />
      </div>
      <div className="park-card-content">
        <h3>{park.name}</h3>
        {parkFit[park.slug.current] && <p className="park-card-fit">{parkFit[park.slug.current]}</p>}
        {park.description && <p>{park.description.substring(0, 100)}...</p>}
        <span className="park-card-action">Explore rides, heights &amp; family fit →</span>
      </div>
      
      <style>{`
        .park-card {
          display: block;
          background: var(--bg-white);
          border: 1px solid var(--border);
          border-radius: 12px;
          overflow: hidden;
          text-decoration: none;
          color: inherit;
          transition: transform 0.2s, box-shadow 0.2s, border-color 0.2s;
        }
        
        .park-card:hover {
          transform: translateY(-2px);
          box-shadow: 0 4px 12px rgba(0,0,0,0.1);
          border-color: var(--primary);
        }
        
        .park-card-image {
          width: 100%;
          height: 160px;
          overflow: hidden;
          background: var(--bg-light);
        }
        
        .park-card-image img {
          width: 100%;
          height: 100%;
          object-fit: cover;
        }
        
        .park-card-content {
          padding: 1rem;
        }
        
        .park-card-content h3 {
          font-family: var(--font-heading);
          font-size: 1.125rem;
          font-weight: 700;
          color: var(--text-dark);
          margin-bottom: 0.5rem;
        }
        
        .park-card-content p {
          font-size: 0.875rem;
          color: var(--text-medium);
          line-height: 1.5;
          margin: 0;
        }

        .park-card-content .park-card-fit {
          color: var(--primary);
          font-weight: 700;
          margin-bottom: 0.45rem;
        }

        .park-card-action {
          display: inline-block;
          color: var(--primary);
          font-size: 0.875rem;
          font-weight: 700;
          margin-top: 0.9rem;
        }
      `}</style>
    </Link>
  );
}
